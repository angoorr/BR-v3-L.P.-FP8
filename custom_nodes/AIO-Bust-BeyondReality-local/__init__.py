"""Workflow-specific registration for authorized local AIO Bust files and independent adapters.
Not the original full members pack. No entitlement checks are overridden.
"""
from pathlib import Path
import importlib.util
from .nodes.aiorbust_image_batch_loader import AiorbustImageBatchLoader
from .nodes.aiorbust_resolution_mp import AiorbustResolutionMP
from .nodes.imageUtils import PreviewImageWithoutMetadata
from .nodes.aiorbust_speed_hd_sampler import AiorbustSpeedHDSampler
from .nodes.aiorbust_eye_detailer import AiorbustEyeBBoxDetectorProvider, AiorbustDetailer
from .nodes.save_image_no_metadata import SaveImageNoMetadataNode

def _load_post(filename, name):
    path = Path(__file__).parent / "post processing" / filename
    spec = importlib.util.spec_from_file_location(f"{__name__}.{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, name)

Aiorbust_Camera_Look = _load_post("Aiorbust_camera_look.py", "Aiorbust_Camera_Look")
Aiorbust_Renoise = _load_post("Aiorbust_Renoïse.py", "Aiorbust_Renoise")
NODE_CLASS_MAPPINGS = {c.__name__: c for c in (
    AiorbustImageBatchLoader, AiorbustResolutionMP, PreviewImageWithoutMetadata,
    AiorbustSpeedHDSampler, AiorbustEyeBBoxDetectorProvider, AiorbustDetailer,
    SaveImageNoMetadataNode, Aiorbust_Camera_Look, Aiorbust_Renoise)}
NODE_DISPLAY_NAME_MAPPINGS = {
    "AiorbustImageBatchLoader": "Aiorbust Image and Video Batch Loader",
    "AiorbustResolutionMP": "Aiorbust Resolution (MP)",
    "PreviewImageWithoutMetadata": "Aiorbust Preview No Metadata",
    "AiorbustSpeedHDSampler": "Aiorbust Speed HD Sampler (compatibility)",
    "AiorbustEyeBBoxDetectorProvider": "Aiorbust HD Ultralytic BBox Loader (compatibility)",
    "AiorbustDetailer": "Aiorbust Detailer (compatibility)",
    "SaveImageNoMetadataNode": "Aiorbust Save Image No Metadata (compatibility)",
    "Aiorbust_Camera_Look": "Aiorbust Camera Look",
    "Aiorbust_Renoise": "Aiorbust Renoise",
}
WEB_DIRECTORY = "./js"
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
