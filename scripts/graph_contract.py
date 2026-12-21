
"""BeyondReality graph invariants shared by static validation and CPU browser evidence."""
from collections import defaultdict, deque
from workflow_export import stages

BUNDLE_SHA256 = "b6f9a241e34fe407a2b57f549bb5bed41b973f930ed3e61603083835b3385f72"


def topology(workflow):
    result = {}
    for scope in stages(workflow):
        graph_id = scope.get("id", "root") if scope is not workflow else "root"
        assert graph_id not in result
        nodes = {str(node["id"]):node for node in scope["nodes"]}
        assert len(nodes) == len(scope["nodes"])
        boundaries = {}
        if scope is not workflow:
            boundaries = {str(scope["inputNode"]["id"]): {"outputs":scope["inputs"]},
                          str(scope["outputNode"]["id"]): {"inputs":scope["outputs"]}}
        ports = {**nodes,**boundaries}
        edges = {}
        successors = defaultdict(list)
        incoming = dict.fromkeys(ports,0)
        for raw in scope["links"]:
            x=raw if isinstance(raw,list) else [raw[k] for k in ("id","origin_id","origin_slot","target_id","target_slot","type")]
            id,a,i,b,j,kind=x
            a,b=str(a),str(b)
            output,input_ = ports[a]["outputs"][i],ports[b]["inputs"][j]
            assert id in (output.get("links") or output.get("linkIds") or []), (graph_id,id,"output")
            assert id==input_.get("link") or id in (input_.get("linkIds") or []), (graph_id,id,"input")
            assert id not in edges
            # Use port names in addition to the link identity. The pinned serializer can compact
            # unconnected widget sockets without changing the active named ports.
            out_name=output["name"]
            if nodes.get(a,{}).get("type")=="ModelAttentionBackend" and output["type"]=="MODEL" and out_name=="model":
                out_name="MODEL"
            if (nodes.get(a,{}).get("type")=="Any Multi-Switch [RvTools]" and output["type"]=="*"
                and nodes.get(b,{}).get("type")=="ComfySwitchNode" and input_["name"]=="on_false"
                and kind=="*"):
                kind="IMAGE"
            edges[id]=(a,out_name,b,input_["name"],kind)
            successors[a].append(b)
            incoming[b]+=1
        queue=deque(a for a in incoming if not incoming[a])
        seen=0
        while queue:
            seen+=1
            for b in successors[queue.popleft()]:
                incoming[b]-=1
                if incoming[b]==0: queue.append(b)
        assert seen == len(ports), graph_id
        result[graph_id]=({id: (n["type"],n["mode"]) for id,n in nodes.items()},edges)
    return result


def check_presentation(source, actual):
    observed = {str(n["id"]):n for n in actual}
    assert len(observed) == len(source["nodes"]) == len(actual)
    for node in source["nodes"]:
        live = observed[str(node["id"])]
        assert live["pos"] == node["pos"], (node["id"], "position")
        assert live["size"][0] >= node["size"][0] - 0.01, (node["id"], "width")


def check_prompt(source, compiled):
    original={n["id"]:n for n in source["nodes"]}
    for node_id, node in original.items():
        if node["type"] == "PrimitiveBoolean" and str(node_id) in compiled:
            assert compiled[str(node_id)]["inputs"]["value"] is node["widgets_values"][0], (node_id, "switch default")
    for node, field in [(1236,"unet_name"),(1190,"unet_name"),(1292,"model"),(3,"clip_name"),(2,"vae_name")]:
        got=compiled[str(node)]
        assert got["class_type"]==original[node]["type"]
        assert got["inputs"][field]==original[node]["widgets_values"][0], (node,field)
    assert compiled["1236"]["inputs"]["weight_dtype"]=="default"
    assert "1199" not in compiled
    assert compiled["1202"]["inputs"]["model"] == ["1236", 0]
    depth_sampling = compiled["1203"]["inputs"]
    assert depth_sampling["model"] == ["1202", 0] and depth_sampling["shift"] == 6
    assert compiled["1204"]["inputs"]["model"] == ["1203", 0]
    depth_attention = compiled["1311"]["inputs"]
    assert depth_attention["on_false"] == ["1203", 0] and depth_attention["on_true"] == ["1204", 0]
    assert compiled["114"]["inputs"]["model"] == ["1311", 0]
    depth_apply = compiled["115"]["inputs"]
    assert depth_apply["model"] == ["114", 0] and depth_apply["control_latent"] == ["113", 0]
    depth_sampler = compiled["1191"]["inputs"]
    assert depth_sampler["model"] == ["115", 0] and depth_sampler["positive"] == ["1205", 0]
    assert tuple(depth_sampler[key] for key in ("sampler_name", "scheduler", "steps", "cfg", "denoise")) == (
        "euler_ancestral", "beta", 8, 1, 1,
    )
    depth_prompt = compiled["1314"]["inputs"]
    assert depth_prompt["on_true"] == compiled["18"]["inputs"]["text"] == ["1293:317", 0]
    assert depth_prompt["on_false"] == ["1312", 0] and depth_prompt["switch"] == ["1313", 0]
    assert compiled["1205"]["inputs"]["text"] == ["1314", 0]
    expected_classes = {1054: "BasicScheduler", 1055: "CFGGuider", 1056: "SamplerCustomAdvanced",
                        1057: "RandomNoise", 1184: "AiorbustSpeedHDSampler"}
    for node_id, class_type in expected_classes.items():
        assert compiled[f"1059:{node_id}"]["class_type"] == class_type
    scheduler = compiled["1059:1054"]["inputs"]
    assert (scheduler["scheduler"], scheduler["steps"], scheduler["denoise"]) == ("simple", 8, 1.0)
    assert scheduler["model"] == ["1303", 0]
    guider = compiled["1059:1055"]["inputs"]
    assert (guider["cfg"], guider["model"], guider["positive"], guider["negative"]) == (1.0, ["1303", 0], ["18", 0], ["1071", 0])
    assert compiled["1059:1057"]["inputs"]["noise_seed"] == 109542645839864
    spectral = compiled["1059:1184"]["inputs"]
    assert tuple(spectral[key] for key in ("base_sampler", "transform", "mode", "model_preset", "scales",
                                          "delta", "manual_sigmas", "spectrum_A", "spectrum_beta", "seed")) == (
        "euler_ancestral", "dwt", "delta_optimal", "custom", "0.5,1.0", 0.01, "0.85", 203.615097,
        1.450000000000009, 1183768150)
    assert compiled["1059:1056"]["inputs"] == {
        "noise": ["1059:1057", 0], "guider": ["1059:1055", 0], "sampler": ["1059:1184", 0],
        "sigmas": ["1059:1054", 0], "latent_image": ["1281", 0]}
    assert all(compiled[str(node)]["inputs"]["samples"] == ["1059:1056", 0] for node in (14,1084))
    correction = compiled["1367"]
    assert correction["class_type"] == "ColorCorrect"
    assert correction["inputs"]["saturation"] == -15
    assert compiled["1340"]["inputs"]["on_true"] == ["1367", 0]
    fixed = compiled["1281"]["inputs"]
    assert (fixed["width"], fixed["height"], fixed["batch_size"]) == (1088, 1440, 1)
    assert compiled["1191"]["inputs"]["latent_image"] == ["1281", 0]
    assert compiled["113"]["inputs"]["latent"] == ["1281", 0]
    final = compiled["1368"]["inputs"]
    assert (final["width"], final["height"], final["crop"], final["image"]) == (1080, 1440, "center", ["1340", 0])
    assert compiled["22"]["inputs"]["images"] == ["1368", 0]
    assert compiled["22"]["inputs"]["format"] == "JPEG"
    # The comparer is frontend-only, so verify its wire in the serialized graph.
    preview_input = next(slot for slot in original[46]["inputs"] if slot["name"] == "image_b")
    assert next(link for link in source["links"] if link[0] == preview_input["link"])[1:5] == [1368, 0, 46, 1]
    assert compiled["1232"]["inputs"]["enable_upscale"] == ["1369", 0]
    assert compiled["1369"]["inputs"]["value"] is False
    assert compiled["1253"]["inputs"]["texture_model"]=="auto (1xSkinContrast-High-SuperUltraCompact)"
    assert compiled["1253"]["inputs"]["skin_detail_amount"]==0.0
    for node in (17,1202):
        fixed={x["lora"]: x["strength"] for x in original[node]["widgets_values"] if isinstance(x,dict) and x.get("on")}
        live={x["lora"]: x["strength"] for x in compiled[str(node)]["inputs"].values()
              if isinstance(x,dict) and x.get("on") and "lora" in x}
        assert live==fixed, (node,"LoRA stack")


def representation_differences(source, actual):
    try:
        assert topology(source)==topology(actual), "Saved graph nodes, modes or named links changed"
        actual_scopes={"root" if g is actual else g["id"]:g for g in stages(actual)}
        for scope in stages(source):
            target=actual_scopes["root" if scope is source else scope["id"]]
            by_id={n["id"]:n for n in target["nodes"]}
            for node in scope["nodes"]:
                # Validate the immutable selections in both active and bypassed branches.
                if node["type"] in {"UNETLoader","OTUNetLoaderW8A8","CLIPLoader","VAELoader",
                    "Krea2ControlLoRALoader","AiorbustEyeBBoxDetectorProvider","SAMLoader","LoadImage","PromptGenOptions"}:
                    original=node.get("widgets_values",[])
                    current=by_id[node["id"]].get("widgets_values",[])
                    assert original and current and original[0]==current[0], (node["id"],"selection")
                if node["type"]=="Power Lora Loader (rgthree)":
                    selected=lambda n:[w for w in n.get("widgets_values",[]) if isinstance(w,dict) and "lora" in w]
                    assert selected(node)==selected(by_id[node["id"]]),(node["id"],"LoRA settings")
    except (AssertionError,KeyError,IndexError,TypeError,ValueError) as error:
        return [{"path":"workflow.graph","change":"contract failure","detail":str(error)}]
    return []
