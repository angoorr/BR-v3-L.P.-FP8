"""Identify build inputs and enforce reuse of the published runtime layers."""
import hashlib
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]


def runtime_key(root):
    dockerfile = (root / "Dockerfile").read_bytes()
    recipe, boundary, _ = dockerfile.partition(b"\nFROM scratch AS project-files\n")
    if not boundary:
        raise ValueError("Runtime and project stages are missing their boundary")
    inputs = {".dockerignore": (root / ".dockerignore").read_bytes(), "runtime recipe": recipe}
    # Local bind mounts in the base recipe. Absolute paths are from other stages.
    for path in re.findall(rb"\bsource=([^,\s]+)", recipe):
        name = path.decode()
        if not name.startswith("/"):
            inputs[name] = (root / name).read_bytes()
    for path in (root / "custom_nodes").rglob("*"):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
            inputs[path.relative_to(root).as_posix()] = path.read_bytes()
    if not any(name.startswith("custom_nodes/") for name in inputs):
        raise ValueError("The base recipe requires its bundled custom node sources")
    hashes = {name: hashlib.sha256(content).hexdigest() for name, content in inputs.items()}
    return hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()


def manifest_layers(path):
    layers = json.loads(path.read_bytes())["layers"]
    if not layers:
        raise ValueError("Image manifest contains no runtime layers")
    result = []
    for layer in layers:
        digest, size = layer["digest"], layer["size"]
        if not re.fullmatch(r"sha256:[0-9a-f]{64}", digest) or type(size) is not int or size <= 0:
            raise ValueError("Invalid layer digest or compressed size")
        result.append((digest, size))
    return result


def verify_reuse(base_path, release_path):
    base = manifest_layers(base_path)
    release = manifest_layers(release_path)
    if release[:len(base)] != base:
        raise ValueError("Release does not preserve the ordered base layer digests and sizes")
    app = release[len(base):]
    if len(app) != 2:
        raise ValueError("Expected exactly two new layers for project files and release evidence")
    return {
        "runtime_layers": len(base),
        "runtime_compressed_bytes": sum(size for _, size in base),
        "release_layers": len(release),
        "release_overlay_layers": len(app),
        "release_overlay_compressed_bytes": sum(size for _, size in app),
    }


if __name__ == "__main__":
    if sys.argv[1:] == ["key"]:
        print(runtime_key(ROOT))
    elif len(sys.argv) == 4 and sys.argv[1] == "verify":
        try:
            print(json.dumps(verify_reuse(*(Path(p) for p in sys.argv[2:])), indent=2))
        except (KeyError, TypeError, ValueError) as exc:
            raise SystemExit(f"Image release blocked: {exc}") from None
    else:
        raise SystemExit("Usage: runtime_layers.py key | verify BASE.json RELEASE.json")
