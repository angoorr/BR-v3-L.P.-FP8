"""ComfyUI registration for Beyond Reality's default route."""
import os
from uuid import uuid4

from aiohttp import web
from server import PromptServer

from .default_route import bind_selected_branches

NODE_CLASS_MAPPINGS = {}


PromptServer.instance.add_on_prompt_handler(bind_selected_branches)

if os.environ.get("BEYONDREALITY_CI_VALIDATE") == "1":
    @PromptServer.instance.routes.post("/beyondreality-ci/validate")
    async def validate_fixture(request):
        # Only CPU CI fixtures enable this route. It exercises validation without queueing inference.
        from execution import validate_prompt

        payload = await request.json()
        if payload.pop("use_hook", True):
            payload = PromptServer.instance.trigger_on_prompt(payload)
        result = await validate_prompt(str(uuid4()), payload["prompt"], None)
        return web.json_response({"valid": result[0], "outputs": result[2], "errors": result[3]})
