"""Partition the installed venv during the image build. No Pod-time unpack step."""
from pathlib import Path


def regular_file_bytes(path):
    files = path.rglob("*") if path.is_dir() else (path,)
    return sum(p.stat().st_size for p in files if p.is_file() and not p.is_symlink())


def partition(root, output, companion_bytes=0):
    groups = [output / str(index) for index in range(2)]
    for directory in groups:
        directory.mkdir(parents=True, exist_ok=True)
    files = []
    residual = 0
    for path in root.rglob("*"):
        if path.is_symlink() or not path.is_file():
            continue
        size = path.stat().st_size
        if size >= 16 * 1024 * 1024:
            files.append((size, path))
        else:
            residual += size
    # Group 1 shares a layer with the rest of the runtime. Include that payload
    # in the initial load so large venv files go to the lighter groups first.
    sizes = [0, companion_bytes, residual]
    for size, path in sorted(files, key=lambda item: (-item[0], item[1].relative_to(root).as_posix())):
        index = sizes.index(min(sizes))
        sizes[index] += size
        if index < len(groups):
            target = groups[index] / path.relative_to(root)
            target.parent.mkdir(parents=True, exist_ok=True)
            path.rename(target)
    print("Estimated uncompressed bytes across three runtime payload layers:", sizes)


if __name__ == "__main__":
    companions = (Path("/opt/ComfyUI"), Path("/tmp/llama-payload"),
                  Path("/tmp/notebook-payload"), Path("/tmp/caddy-payload"))
    partition(Path("/opt/venv"), Path("/runtime-parts"), sum(map(regular_file_bytes, companions)))
