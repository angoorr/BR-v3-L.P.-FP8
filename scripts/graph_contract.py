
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
    for node, field in [(1236,"unet_name"),(1199,"unet_name"),(1292,"model"),(3,"clip_name"),(2,"vae_name")]:
        got=compiled[str(node)]
        assert got["class_type"]==original[node]["type"]
        assert got["inputs"][field]==original[node]["widgets_values"][0], (node,field)
    assert compiled["1236"]["inputs"]["weight_dtype"]=="default"
    first, second = compiled["1059"], compiled["1366"]
    for sampler, expected in ((first, ("linear/euler", "beta", 12, 1.0)),
                              (second, ("exponential/res_4s_munthe-kaas", "kl_optimal", 3, 0.27))):
        assert sampler["class_type"] == "ClownsharKSampler_Beta"
        inputs = sampler["inputs"]
        assert tuple(inputs[key] for key in ("sampler_name", "scheduler", "steps", "denoise")) == expected
        assert (inputs["steps_to_run"], inputs["eta"], inputs["cfg"]) == (-1, 0.0, 1.0), "Finish the noise schedule before decoding"
    assert first["inputs"]["seed"] == second["inputs"]["seed"]
    assert first["inputs"]["model"] == ["1303", 0]
    assert second["inputs"]["model"] == ["1373", 0]
    assert second["inputs"]["positive"] == ["1374", 0] and second["inputs"]["negative"] == ["1375", 0]
    assert compiled["1370"]["inputs"]["model"] == compiled["17"]["inputs"]["model"] == ["1301", 0]
    assert compiled["1370"]["inputs"]["clip"] == compiled["17"]["inputs"]["clip"] == ["3", 0]
    assert compiled["1371"]["inputs"]["model"] == ["1370", 0]
    assert compiled["1372"]["inputs"]["model"] == ["1371", 0]
    assert compiled["1373"]["inputs"]["on_false"] == ["1371", 0]
    assert compiled["1373"]["inputs"]["on_true"] == ["1372", 0]
    assert compiled["1373"]["inputs"]["switch"] == ["1302", 0]
    assert compiled["1374"]["inputs"]["clip"] == compiled["1375"]["inputs"]["clip"] == ["1370", 1]
    assert compiled["1374"]["inputs"]["text"] == compiled["18"]["inputs"]["text"]
    assert second["inputs"]["latent_image"] == ["1059", 1]
    baseline = compiled["1377"]
    assert baseline["class_type"] == "KSampler"
    inputs = baseline["inputs"]
    assert tuple(inputs[key] for key in ("sampler_name", "scheduler", "steps", "denoise", "cfg")) == ("euler", "beta", 12, 1.0, 1.0)
    assert inputs["seed"] == first["inputs"]["seed"]
    assert inputs["model"] == ["1371", 0]
    assert inputs["positive"] == ["1374", 0] and inputs["negative"] == ["1375", 0]
    route = compiled["1378"]
    assert route["class_type"] == "ComfySwitchNode"
    assert route["inputs"] == {"on_false": ["1377", 0], "on_true": ["1366", 0], "switch": ["1376", 0]}
    assert compiled["1376"]["inputs"]["value"] is False
    assert all(compiled[str(node)]["inputs"]["samples"] == ["1378", 0] for node in (14,1084))
    correction = compiled["1367"]
    assert correction["class_type"] == "ColorCorrect"
    assert correction["inputs"]["saturation"] == -15
    assert compiled["1340"]["inputs"]["on_true"] == ["1367", 0]
    fixed = compiled["1281"]["inputs"]
    assert (fixed["width"], fixed["height"], fixed["batch_size"]) == (1088, 1440, 1)
    assert all(compiled[str(node)]["inputs"]["latent_image"] == ["1281", 0] for node in (1059,1191,1377))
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
    for node in (17,1202,1370):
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
