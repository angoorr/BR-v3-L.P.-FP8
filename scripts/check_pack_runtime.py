from importlib.metadata import packages_distributions
import cv2
import numpy
import onnxruntime
import torch
import transformers
import ultralytics
from transformers import VitMatteImageProcessor, VitMatteForImageMatting

providers=packages_distributions()
if providers.get("cv2")!=["opencv-contrib-python"]:
    raise RuntimeError(f"Expected only opencv-contrib-python, found {providers.get('cv2')}")
if providers.get("onnxruntime")!=["onnxruntime-gpu"]:
    raise RuntimeError(f"Expected only onnxruntime-gpu, found {providers.get('onnxruntime')}")
image=numpy.ones((5,5),numpy.float32)
if not numpy.allclose(cv2.ximgproc.guidedFilter(image,image,1,0.01),image):
    raise RuntimeError("LayerStyle guidedFilter failed")
if torch.version.cuda!="13.0":
    raise RuntimeError(f"Expected PyTorch CUDA 13.0, found {torch.version.cuda}")
