"""Verified default-route assets and the saved workflow's static switch selections."""
from pathlib import Path

WORKFLOW_ID = "647a1b7a-f8ac-4d30-b2ae-ab659b46e9cc"
MILA_PATH = "loras/mila-volkov.safetensors"
READY_FILE = Path("/run/beyondreality-default-weights-ready")
AUTO_PROMPT_READY_FILE = Path("/run/beyondreality-auto-prompt-weights-ready")
FULL_STATUS = Path("/run/beyondreality-status.json")

DEFAULT_ASSET_IDS = frozenset({
    "raw", "kclip", "wan", "klein", "fclip", "fvae", "details", "real3d", "textfusion",
    "candid", "lcs", "samsung", "i2i", "hires", "skincontrast", "sam31", "itf",
})
AUTO_PROMPT_ASSET_IDS = frozenset({"gguf", "mmproj"})

# Static Boolean connections audited against the shipped graphToPrompt export.
SWITCH_CONTROLS = {
    "1293:313": "1297", "1293:314": "1296", "1293:315": "1295",
    "1299": "1298", "1301": "1300", "1303": "1302", "1305": "1304",
    "1307": "1306", "1309": "1308", "1311": "1310", "1314": "1313",
    "1316": "1315", "1318": "1317", "1320": "1319", "1321": "1319",
    "1322": "1319", "1324": "1323", "1326": "1325", "1328": "1327",
    "1330": "1329", "1332": "1331", "1334": "1333", "1336": "1335",
    "1338": "1337", "1340": "1339",
}


def bind_selected_branches(payload):
    """Keep the selected input identical while excluding its unused peer from validation."""
    workflow = payload
    for key in ("extra_data", "extra_pnginfo", "workflow"):
        workflow = workflow.get(key)
        if not isinstance(workflow, dict):
            return payload
    prompt = payload.get("prompt")
    if workflow.get("id") != WORKFLOW_ID or not isinstance(prompt, dict):
        return payload
    replacement = {}
    for switch_id, control_id in SWITCH_CONTROLS.items():
        control = prompt.get(control_id, {})
        switch = prompt.get(switch_id, {})
        selected = control.get("inputs", {}).get("value")
        if (control.get("class_type") != "PrimitiveBoolean" or type(selected) is not bool
                or switch.get("class_type") != "ComfySwitchNode"):
            return payload
        inputs = switch.get("inputs", {})
        if inputs.get("switch") != [control_id, 0]:
            return payload
        active = inputs.get("on_true" if selected else "on_false")
        inactive = "on_false" if selected else "on_true"
        if (not isinstance(active, list) or len(active) != 2 or not isinstance(active[0], str)
                or active[0] not in prompt or type(active[1]) is not int or inactive not in inputs):
            return payload
        replacement[switch_id] = {**switch, "inputs": {**inputs, inactive: active}}
    return {**payload, "prompt": {**prompt, **replacement}}
