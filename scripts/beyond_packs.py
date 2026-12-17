"""Apply source-scoped pack compatibility rules and inventory Linux requirements."""
from pathlib import Path
import json, tomllib
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

from pack_archives import ROOT, install_packs

# These exact archives were audited for the registered classes and imports used.
# The contrib wheel provides every standard OpenCV function plus guidedFilter.
CV = {"opencv-python", "opencv-python-headless", "opencv-contrib-python", "opencv-contrib-python-headless"}
CV_PACKS = {"ComfyUI-KJNodes", "ComfyUI-Impact-Pack", "ComfyUI-Impact-Subpack",
            "comfyui_controlnet_aux", "RES4LYF"}
SCOPED = {
    "CRT-Nodes": ("py.crt_post_process_node", "CRTPostProcessNode", "CRT Post-Process Suite", "Post-Process Suite (CRT)"),
    "ComfyUI_LayerStyle_Advance": ("py.human_parts_ultra", "LS_HumanPartsUltra", "LayerMask: HumanPartsUltra", "LayerMask: Human Parts Ultra(Advance)"),
}


def isolate_layerstyle_imports(directory):
    # HumanPartsUltra imports package-relative helpers. Its private py/
    # directory also has a sam2 package intended for relative imports.
    module=directory/"py/imagefunc.py"
    text=module.read_text(encoding="utf-8-sig")
    statement="sys.path.append(os.path.dirname(os.path.abspath(__file__)))"
    if text.splitlines().count(statement)!=1 or not (module.parent/"sam2/__init__.py").is_file():
        raise RuntimeError("Review LayerStyle Advance private import path on source drift")
    module.write_text(text.replace(statement+"\n","",1),encoding="utf-8")


def register_beta57_for_impact(directory):
    # Impact Pack reads the handler map. Expose the pinned RES4LYF implementation there.
    module = directory / "res4lyf.py"
    source = module.read_text(encoding="utf-8")
    anchor = "    comfy.samplers.calculate_sigmas = calculate_sigmas_RES4LYF\n"
    if source.count(anchor) != 1:
        raise RuntimeError("Review RES4LYF scheduler registration on source drift")
    handler = '''    comfy.samplers.SCHEDULER_HANDLERS.setdefault(
        "beta57", comfy.samplers.SchedulerHandler(
            lambda model_sampling, steps: calculate_sigmas_RES4LYF(model_sampling, "beta57", steps)
        )
    )
'''
    module.write_text(source.replace(anchor, anchor + handler), encoding="utf-8")


def configure(root, packs):
    dependencies = {
        "blend-modes==2.2.0", "opencv-contrib-python==4.13.0.92", "onnxruntime-gpu==1.27.0", "pymatting",
        "ultralytics==8.3.162", "albumentationsx==2.0.9",
        "numpy==2.3.5", "transformers==4.57.6", "kornia", "gguf", "psutil", "packaging",
        "colorama", "pynvml", "imageio", "pillow", "pyyaml",
    }
    for pack in [*packs, {"name":"AIO-Bust-BeyondReality-local"}]:
        name = pack["name"]
        directory = root / name
        if name == "RES4LYF":
            register_beta57_for_impact(directory)
        if name in SCOPED:
            if name=="ComfyUI_LayerStyle_Advance":
                isolate_layerstyle_imports(directory)
            module, implementation, node_type, title = SCOPED[name]
            entry = directory / "__init__.py"
            provider = directory.joinpath(*module.split(".")).with_suffix(".py")
            original = provider.read_text(encoding="utf-8")
            if f"class {implementation}" not in original or node_type not in entry.read_text(encoding="utf-8-sig") + original:
                raise RuntimeError(f"Scoped provider changed: {name}")
            entry.write_text(f"""from .{module} import {implementation}
NODE_CLASS_MAPPINGS = {{{node_type!r}: {implementation}}}
NODE_DISPLAY_NAME_MAPPINGS = {{{node_type!r}: {title!r}}}
""", encoding="utf-8")
            if name=="CRT-Nodes":
                candidates=[f for f in (directory/"js").rglob("*.js")
                            if "CRT Post-Process Suite" in f.read_text(encoding="utf-8",errors="replace")]
                if len(candidates)!=1:
                    raise RuntimeError("CRT v2.0.7 frontend registration did not match the locked archive")
                import shutil
                selected=directory/"workflow_js"
                selected.mkdir(exist_ok=True)
                shutil.copyfile(candidates[0],selected/candidates[0].name)
                with entry.open("a",encoding="utf-8") as output:
                    output.write('WEB_DIRECTORY = "./workflow_js"\n')
            continue
        if name=="ComfyLiterals":
            entry=directory/"__init__.py"
            text=entry.read_text(encoding="utf-8")
            anchor='symlink_web_dir("js", EXTENSION_NAME)'
            if text.count(anchor)!=1 or not (directory/"js").is_dir():
                raise RuntimeError("ComfyLiterals frontend registration changed")
            entry.write_text(text.replace(anchor,'WEB_DIRECTORY = "./js"'),encoding="utf-8")
        if name=="ComfyUI-Custom-Scripts":
            # The existing autocomplete handler returns 404 until this optional list exists.
            path=directory/"user/autocomplete.txt"
            path.parent.mkdir(exist_ok=True)
            path.touch(exist_ok=True)
        if name=="ComfyUI-Prompt-Manager":
            # Only PromptGenerator and PromptGenOptions are in this graph. Keep its
            # normal JS plus imported helpers, but skip unrelated optional UI modules
            # that probe or assume a separately installed LoRA Manager.
            import shutil
            selected=directory/"workflow_js"
            selected.mkdir(exist_ok=True)
            names=("prompt_generator.js","prompt_browser.js","prompt_browser_edit.js",
                   "prompt_store_adapters.js","prompt_text_lock.js","path_browser.js",
                   "prompt_composer_common.js",
                   "all.png","placeholder.png")
            for filename in names:
                shutil.copyfile(directory/"js"/filename,selected/filename)
            with (directory/"__init__.py").open("a",encoding="utf-8") as f:
                f.write('\nWEB_DIRECTORY = "./workflow_js"\n')
        listed=set()
        txt=directory/"requirements.txt"
        if txt.is_file():
            listed.update(line.strip() for line in txt.read_text(encoding="utf-8-sig").splitlines()
                          if line.strip() and not line.lstrip().startswith("#"))
        py=directory/"pyproject.toml"
        if py.is_file():
            listed.update(tomllib.loads(py.read_text(encoding="utf-8-sig")).get("project",{}).get("dependencies",[]))
        for raw in listed:
            item=Requirement(raw)
            dist=canonicalize_name(item.name)
            if name in CV_PACKS and dist in CV:
                continue
            if name=="comfyui_controlnet_aux" and dist=="albumentations":
                continue
            dependencies.add(raw)
    texture=root/"comfyui-skin-detailer/texture.py"
    source=texture.read_text(encoding="utf-8")
    anchor='    if selection.startswith("auto"):\n'
    if source.count(anchor)!=1:
        raise RuntimeError("Review SkinDetailer 1.5.0 texture selection drift")
    texture.write_text(source.replace(anchor,'''    if selection == LEGACY_AUTO_TEXTURE_LABEL:
        selection = "1xSkinContrast-High-SuperUltraCompact.pth"
'''+anchor),encoding="utf-8")
    ui=root/"comfyui-skin-detailer/web/skin_detailer.js"
    script=ui.read_text(encoding="utf-8")
    selector='texture.value.startsWith("auto")'
    if script.count(selector)!=1:
        raise RuntimeError("SkinDetailer legacy label restoration moved")
    ui.write_text(script.replace(selector,selector+' && texture.value !== "auto (1xSkinContrast-High-SuperUltraCompact)"'),encoding="utf-8")
    node=root/"comfyui-skin-detailer/node.py"
    schema=node.read_text(encoding="utf-8")
    start=schema.index('"skin_detail_amount": ("FLOAT"')
    end=schema.index('}),',start)
    slot=schema[start:end]
    if slot.count('"default": 0.65')!=1:
        raise RuntimeError("SkinDetailer reference synthesis default moved")
    schema=schema[:start]+slot.replace('"default": 0.65','"default": 0.0')+schema[end:]
    schema=schema.replace("skin_detail_amount: float = 0.65", "skin_detail_amount: float = 0.0")
    node.write_text(schema,encoding="utf-8")
    return sorted(dependencies)


if __name__=="__main__":
    packs=json.loads(Path("/tmp/packs.json").read_bytes())
    install_packs(packs)
    Path("/tmp/pack-requirements.txt").write_text("\n".join(configure(ROOT,packs))+"\n")

