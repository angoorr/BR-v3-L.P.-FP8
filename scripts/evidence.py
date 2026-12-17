from pathlib import Path
import hashlib
import json
from default_route import WORKFLOW_NAME

def identity():
    paths = [Path("/opt/ComfyUI/user/default/workflows") / WORKFLOW_NAME]
    for root in (Path("/usr/local/lib/beyondreality"), Path("/usr/local/share/runpod")):
        paths.extend(f for f in root.rglob("*") if f.is_file() and f.name not in {"preflight-result.json", "api-smoke.json"} and f.suffix in (".py",".json"))
    base=Path("/opt/ComfyUI")
    paths.append(base/"input/rawlusti_inspiration_placeholder.png")
    from patch_frontend import BUNDLE, PATCHED
    from importlib.metadata import distribution
    asset=Path(distribution("comfyui-frontend-package").locate_file("comfyui_frontend_package/static/assets"))/BUNDLE
    if hashlib.sha256(asset.read_bytes()).hexdigest()!=PATCHED:
        raise RuntimeError("Runtime LiteGraph asset digest does not match the checked repair")
    paths.append(asset)
    user_nodes=base/"custom_nodes/AIO-Bust-BeyondReality-local"
    paths.extend(f for f in user_nodes.rglob("*") if f.is_file() and f.suffix in {".py",".js",".txt"})
    return hashlib.sha256(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)},sort_keys=True).encode()).hexdigest()

