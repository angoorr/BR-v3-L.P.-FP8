import hashlib
import json
from pathlib import Path, PurePosixPath
from graph_contract import topology
from workflow_export import stages

ROOT=Path(__file__).resolve().parents[1]
def read(relative):
    return json.loads((ROOT/relative).read_bytes())

raw=(ROOT/"workflows/Original.json").read_bytes()
audit=read("manifest/graph-audit.json")["Original"]
assert hashlib.sha256(raw).hexdigest()==audit["sha256"]=="f78dd43079f305e0e21febb1f5367dc2c3eaed54b87dababd0f39913e316899f"
graph=json.loads(raw)
scopes=list(stages(graph))
assert len(scopes)==7
assert sum(len(g["nodes"]) for g in scopes)==176
assert sum(len(g["links"]) for g in scopes)==337
topology(graph)
fingerprint={(g.get("name","root"),n["id"],n["type"],n["mode"]) for g in scopes for n in g["nodes"]}
nodes=read("manifest/nodes.json")
assert fingerprint=={(n["scope"],n["id"],n["type"],n["mode"]) for n in nodes}
assets=read("manifest/assets.lock.json")
assert len(assets)==len({a["destination"] for a in assets})==28
prohibited={"breast_size_v2_krea2_loraholic.safetensors","ass_v2_krea2_loraholic.safetensors","k41ajnkv2_000002750.safetensors"}
assert all(x.encode() not in raw for x in prohibited)
for a in assets:
    name=PurePosixPath(a["destination"])
    assert not name.is_absolute() and ".." not in name.parts and name.name not in prohibited
    assert len(bytes.fromhex(a["sha256"]))==32 and a["bytes"]>0
    assert all(u.startswith("https://") for u in a["urls"])
    assert a["nodes"] and set(a["nodes"])<={entry["id"] for entry in nodes}
raw_asset=next(a for a in assets if a["id"]=="raw")
assert raw_asset["urls"][0]=="https://civitai.red/api/download/models/3285012?fileId=3169481"
assert len(raw_asset["urls"])==2 and raw_asset["urls"][1].startswith("https://huggingface.co/")
packs=read("manifest/packs.json")
assert len(packs)==21 and len({p["name"] for p in packs})==21
assert {n["pack"] for n in nodes}<={p["name"] for p in packs}|{"ComfyUI","AIO-Bust-BeyondReality-local"}
assert all(len(bytes.fromhex(p["sha256"]))==32 for p in packs)
assert len(read("manifest/llama-release.json"))==2
assert (ROOT/"input/rawlusti_inspiration_placeholder.png").read_bytes().startswith(b"\x89PNG")
assert "workflows/Original.json -text" in (ROOT/".gitattributes").read_text()
assert not any(p.name=="Prompt_Review_Only.json" for p in ROOT.rglob("*.json"))
# Establish the Hugging Face versions before the core install can resolve them.
dockerfile=(ROOT/"Dockerfile").read_text(encoding="utf-8")
core_install, pack_install = [
    line for line in dockerfile.splitlines() if "pip install --no-compile" in line and "-r requirements.txt" in line
]
constraint_line=next(line for line in dockerfile.splitlines() if ">/tmp/cuda-constraints" in line)
for requirement in ("transformers==4.57.6", "huggingface-hub==0.36.2", "tokenizers==0.22.2"):
    assert requirement in constraint_line.split(chr(92)+"n"), f"Missing early constraint: {requirement}"
for install in (core_install,pack_install):
    assert "-c /tmp/cuda-constraints " in install, "Core and pack installs must use the same constraints"
    assert dockerfile.index(constraint_line)<dockerfile.index(install)

assembly, runtime = dockerfile.split("FROM system AS runtime", 1)
assert assembly.count("python /tmp/patch_frontend.py") == 1
assert assembly.index("-r /tmp/pack-requirements.txt") < assembly.index("python /tmp/patch_frontend.py")
assert assembly.index("python /tmp/patch_frontend.py") < assembly.index("> /runtime.SHA256")
assert runtime.count("COPY --from=assembled") == 5
assert all(f"COPY --from=assembled /runtime-parts/{index}/ /opt/venv/" in runtime for index in range(3))
assert "COPY --from=assembled /opt/venv/ /opt/venv/" in runtime
assert "COPY --from=assembled /opt/ComfyUI/ /opt/ComfyUI/" in runtime
assert all(item in runtime for item in ("sha256sum --quiet", "pip check", "python /tmp/check_pack_runtime.py"))
assert "-r /tmp/pack-requirements.txt" not in runtime
assert "FROM runtime AS production" in runtime
assert "COPY --from=checked /release/" in runtime

print("Verified exact workflow, 176 nodes, 337 links, required asset IDs, Civitai priority and package structure.")
