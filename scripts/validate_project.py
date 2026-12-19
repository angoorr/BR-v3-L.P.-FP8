import hashlib
import json
from pathlib import Path, PurePosixPath
from graph_contract import topology
from workflow_export import stages
from default_route import WORKFLOW_NAME

ROOT=Path(__file__).resolve().parents[1]
def read(relative):
    return json.loads((ROOT/relative).read_bytes())

workflow_path=ROOT/"workflows"/WORKFLOW_NAME
raw=workflow_path.read_bytes()
audit=read("manifest/graph-audit.json")[Path(WORKFLOW_NAME).stem]
expected_sha256="c2b41ab1501721ca4d471f22ebf1c4c199db793b657021cbc46835c464e13ba9"
actual_sha256=hashlib.sha256(raw).hexdigest()
if actual_sha256 != expected_sha256 or audit["sha256"] != expected_sha256:
    raise SystemExit(f"Workflow SHA-256 mismatch for workflows/{WORKFLOW_NAME}. "
                     f"Expected {expected_sha256}, found {actual_sha256} in the file "
                     f"and {audit['sha256']} in the manifest. Commit both from the same ZIP.")
graph=json.loads(raw)
scopes=list(stages(graph))
assert len(scopes)==5
assert sum(len(g["nodes"]) for g in scopes)==188
assert sum(len(g["links"]) for g in scopes)==311
topology(graph)
main_nodes = {node["id"]: node for node in graph["nodes"]}
for node_id, sampler, scheduler, steps, denoise in (
    (1059, "linear/euler", "beta", 12, 1.0),
    (1366, "exponential/res_4s_munthe-kaas", "kl_optimal", 3, 0.27),
):
    node = main_nodes[node_id]
    assert node["type"] == "ClownsharKSampler_Beta"
    assert node["widgets_values"][:7] == [0.0, sampler, scheduler, steps, -1, denoise, 1.0], node_id
switches = {n["id"]: n["widgets_values"][0] for n in graph["nodes"] if n["type"] == "PrimitiveBoolean"}
assert len(switches) == 24
assert switches[1369] is switches[1376] is False
assert {node for node, enabled in switches.items() if enabled} == {1302, 1310, 1339}
fingerprint={(g.get("name","root"),n["id"],n["type"],n["mode"]) for g in scopes for n in g["nodes"]}
nodes=read("manifest/nodes.json")
assert fingerprint=={(n["scope"],n["id"],n["type"],n["mode"]) for n in nodes}
assets=read("manifest/assets.lock.json")
assert len(assets)==len({a["destination"] for a in assets})==29
prohibited={"breast_size_v2_krea2_loraholic.safetensors","ass_v2_krea2_loraholic.safetensors","k41ajnkv2_000002750.safetensors"}
assert all(x.encode() not in raw for x in prohibited)
for a in assets:
    name=PurePosixPath(a["destination"])
    assert not name.is_absolute() and ".." not in name.parts and name.name not in prohibited
    assert len(bytes.fromhex(a["sha256"]))==32 and a["bytes"]>0
    assert all(u.startswith("https://") for u in a["urls"])
    assert a["nodes"] and set(a["nodes"])<={entry["id"] for entry in nodes}
mirror_files = {
    "useful": "Verite_realism.safetensors",
    "textfusion": "Capitan01R_Krea2_TextFusion_Refusal_Reduction_v2_FullRank.safetensors",
    "detailed_emotions": "Emotions%20V1.safetensors",
    "flyaways": "SchmusRealism_Flyaways.safetensors",
    "detailer": "Detailer-KREA2%20%281%29.safetensors",
    "instagram": "instagram_aesthetic_krea2.safetensors",
    "snof": "snofs_krea_v1_6%20%281%29.safetensors",
    "krea2_nud3": "krea2_nud3.safetensors",
}
mirror_root = "https://huggingface.co/angoorr/LoRA-Stack-Krea2/resolve/f9e31f442ab50ac2861191a26b0714b9a23319d0/"
for asset_id, filename in mirror_files.items():
    asset = next(a for a in assets if a["id"] == asset_id)
    assert asset["urls"][0] == mirror_root + filename and asset["nodes"] == [17]
    assert asset["verified_mirror_primary"] and asset["urls"][0] in asset["anonymous_urls"]
    assert "primary_token" not in asset and "requires_token" not in asset
verite = next(a for a in assets if a["id"] == "useful")
assert verite["urls"][1] == "https://huggingface.co/f23gg/Krea-2-NSFW-V5/resolve/45263ccb4d3072f48746811edbf7a94faa3ca839/Verite_realism.safetensors"
assert verite["anonymous_urls"] == verite["urls"][:2]
replacement = next(a for a in assets if a["id"] == "krea2_nud3")
assert replacement["destination"] == "loras/krea2_nud3.safetensors" and len(replacement["urls"]) == 1
assert replacement["bytes"] == 228_587_712
assert replacement["sha256"] == "8217d7ab562b370957960525875f3f3953ee9886f643adfb1a6e268b0fbb228d"
assert b"bettershi.safetensors" not in raw and "bettershi" not in {a["id"] for a in assets}

slider=next(a for a in assets if a["id"]=="smartphone_slider")
assert slider["urls"][0] == "https://civitai.red/api/download/models/3151907?fileId=3032561"
assert slider["anonymous_urls"] == [slider["urls"][1]]
assert slider["urls"][1] == "https://huggingface.co/reverentelusarca/elusarcas-krea2-smartphone-photography-lora/resolve/de7c66a2f0078d2c17bcc02b1802f3e84104f285/krea-smartphone-photo-slider.safetensors"
assert slider["bytes"] == 28_627_768
assert slider["sha256"] == "6468a57747ee8953036aedc28eba2034ad6355789151f4f85ef63260ed3fa2ce"

raw_asset=next(a for a in assets if a["id"]=="raw")
flyaways=next(a for a in assets if a["id"]=="flyaways")
beyond=next(a for a in assets if a["id"]=="beyond")
assert {"klein", "fclip", "fvae", "lcs", "samsung", "i2i", "hires"}.isdisjoint(a["id"] for a in assets)
loader=next(n for n in graph["nodes"] if n["id"]==1199)
assert PurePosixPath(beyond["destination"]).name == loader["widgets_values"][0] == loader["widgets_values_named"]["unet_name"]
assert loader["widgets_values"][0] == "beyondrealismnsfwkrea2.safetensors"
assert b"Beyondrealism2.safetensors" not in raw
assert loader["widgets_values"][0] == PurePosixPath(beyond["urls"][0]).name
for name in ("flux-2-klein-9b", "flux2-vae", "Samsung_fluxklein9b", "TextEncodeEditAdvanced",
             "Qwen3.6-27B-Q4_K_M.gguf", "mmproj-Qwen3.6-27B-BF16.gguf",
             'Qwen3.6-27B-Uncensored-HauhauCS-Aggressive-Q4_K_P.gguf', 'mmproj-Qwen3.6-27B-Uncensored-HauhauCS-Aggressive-f16.gguf', 'rawgirlKrea2INT8_v10.safetensors'):
    for relative in ("manifest/assets.lock.json", "manifest/nodes.json", "manifest/packs.json"):
        assert name.lower().encode() not in (ROOT / relative).read_bytes().lower(), (name, relative)
    assert name.lower().encode() not in raw.lower(), name
gguf = next(a for a in assets if a["id"] == "gguf")
mmproj = next(a for a in assets if a["id"] == "mmproj")
qwen = next(n for n in graph["nodes"] if n["id"] == 1292)
gguf_name = PurePosixPath(gguf["destination"]).name
assert qwen["widgets_values"][0] == gguf_name
assert gguf_name == PurePosixPath(gguf["urls"][0]).name and gguf_name.endswith("-Q5_K_P.gguf")
assert PurePosixPath(mmproj["destination"]).name == "mmproj-" + gguf_name.removesuffix("-Q5_K_P.gguf") + "-BF16.gguf"
assert mmproj["identity_source"] == gguf["identity_source"]
assert [a["destination"] for a in assets if a["destination"].startswith("gguf/")] == [
    gguf["destination"], mmproj["destination"],
]
main_loras=next(node["widgets_values"] for node in graph["nodes"] if node["id"]==17)
assert {"on": False, "lora": PurePosixPath(flyaways["destination"]).name,
        "strength": -0.5, "strengthTwo": None} in main_loras
expected_added = {"detailer": "Detailer-KREA2.safetensors", "useful": "Verite_realism.safetensors",
                  "instagram": "instagram_aesthetic_krea2.safetensors", "snof": "snofs_krea_v1_6.safetensors"}
for asset_id, filename in expected_added.items():
    row = next(a for a in assets if a["id"] == asset_id)
    assert row["destination"] == f"loras/{filename}"
    assert {"on": False, "lora": filename, "strength": 1,
            "strengthTwo": None} in main_loras
assert raw_asset["urls"][0]=="https://civitai.red/api/download/models/3338923?fileId=3286313"
assert len(raw_asset["urls"])==2 and raw_asset["urls"][1].startswith("https://huggingface.co/")
raw_name = PurePosixPath(raw_asset["destination"]).name
assert raw_name == "RawGirlKreaV2.safetensors"
assert switches[1300] is False and switches[1319] is False
for node in (1190, 1236):
    selected = next(n for n in graph["nodes"] if n["id"] == node)
    assert selected["widgets_values"][0] == selected["widgets_values_named"]["unet_name"] == raw_name
assert {x["lora"] for x in main_loras if isinstance(x, dict) and x.get("on")} == {
    "mila-volkov.safetensors", "krea-smartphone-photo-slider.safetensors",
}
assert {x["lora"]: x["strength"] for x in main_loras if isinstance(x, dict) and x.get("on")} == {
    "mila-volkov.safetensors": 1.0, "krea-smartphone-photo-slider.safetensors": 1.5,
}
second_loras = next(node["widgets_values"] for node in graph["nodes"] if node["id"] == 1370)
assert {x["lora"]: x["strength"] for x in second_loras if isinstance(x, dict) and x.get("on")} == {
    "mila-volkov.safetensors": 1.0,
}
packs=read("manifest/packs.json")
assert len(packs)==21 and len({p["name"] for p in packs})==21
assert {n["pack"] for n in nodes}<={p["name"] for p in packs}|{"ComfyUI","AIO-Bust-BeyondReality-local"}
assert all(len(bytes.fromhex(p["sha256"]))==32 for p in packs)
assert len(read("manifest/llama-release.json"))==2
assert (ROOT/"input/rawlusti_inspiration_placeholder.png").read_bytes().startswith(b"\x89PNG")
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

assembly, stages_text = dockerfile.split("FROM system AS runtime-base\n", 1)
runtime, project = stages_text.split("FROM scratch AS project-files\n", 1)
assert assembly.count("python /tmp/patch_frontend.py") == 1
assert assembly.index("-r /tmp/pack-requirements.txt") < assembly.index("python /tmp/patch_frontend.py")
assert assembly.index("python /tmp/patch_frontend.py") < assembly.index("> /runtime.SHA256")
assert runtime.count("COPY --from=assembled") == 3
assert "COPY --from=assembled /runtime-parts/1/ /opt/venv/" in runtime
assert runtime.count("\nRUN ") == 1
assert "WORKDIR " not in runtime
assert "COPY --from=assembled /runtime-parts/0/ /opt/venv/" in runtime
assert "source=/runtime-parts/2,target=/tmp/venv-payload" in runtime
assert "COPY --from=assembled /opt/venv/ /opt/venv/" in runtime
assert "cp -a /tmp/comfy-payload/. /opt/ComfyUI/" in runtime
assert all(item in runtime for item in ("sha256sum --quiet", "pip check", "python /tmp/check_pack_runtime.py"))
assert "-r /tmp/pack-requirements.txt" not in runtime
assert "COPY --from=project-files" not in runtime
assert "ARG RUNTIME_BASE=runtime-base" in assembly
assert "FROM ${RUNTIME_BASE} AS app-base" in project
assert "FROM app-base AS runtime\nCOPY --from=project-files / /" in project
assert "cd /opt/ComfyUI && exec /opt/venv/bin/python" in project
assert "FROM project-files AS release-files\nCOPY --from=checked /release/ /usr/local/share/runpod/" in project
assert project.split("FROM app-base AS production\n", 1)[1].strip() == "COPY --from=release-files / /"
required_context_excludes = {".git", ".github", "outputs", ".env*", "**/__pycache__",
                             "**/*.pyc", "**/*.safetensors", "**/*.pth", "**/*.pt"}
actual_context_excludes = {line.strip() for line in (ROOT / ".dockerignore").read_text().splitlines()
                           if line.strip() and not line.lstrip().startswith("#")}
assert actual_context_excludes == required_context_excludes, "Restore the release ZIP's root .dockerignore"

print("Verified friendly workflow, 188 nodes, 311 links, raw iPhone defaults and package structure.")
