"""Independent adapter to Impact Pack + Subpack; not original Aiorbust code."""
import nodes
import torch
import torch.nn.functional as F


def provider(name):
    cls=nodes.NODE_CLASS_MAPPINGS.get(name)
    if cls is None: raise RuntimeError(f'Missing upstream node {name}; install Impact Pack/Subpack.')
    return cls

class ResolutionModel:
    """Proxy YOLO invocation so both detect and detect_combined honor imgsz."""
    def __init__(self, model, size): self.model,self.size=model,int(size)
    def __getattr__(self,key): return getattr(self.model,key)
    def __call__(self,*args,**kwargs):
        kwargs['imgsz']=self.size
        return self.model(*args,**kwargs)

class AiorbustEyeBBoxDetectorProvider:
    @classmethod
    def INPUT_TYPES(cls):
        schema=provider('UltralyticsDetectorProvider').INPUT_TYPES()
        return {'required': {'model_name':schema['required']['model_name'], 'imgsz':('INT',{'default':1280,'min':32,'max':4096,'step':32})}}
    RETURN_TYPES=('BBOX_DETECTOR','SEGM_DETECTOR')
    RETURN_NAMES=RETURN_TYPES
    FUNCTION='load'
    CATEGORY='Aiorbust/Compatibility'
    def load(self,model_name,imgsz):
        p=provider('UltralyticsDetectorProvider')()
        out=getattr(p,p.FUNCTION)(model_name=model_name)
        wrapped=0
        for detector in out:
            if getattr(detector,'bbox_model',None) is not None:
                detector.bbox_model=ResolutionModel(detector.bbox_model,imgsz)
                wrapped+=1
        if not wrapped: raise RuntimeError('Unsupported Impact Subpack detector interface')
        return tuple(out)

class FixedSegs:
    def __init__(self,segs): self.segs=segs
    def setAux(self,x): pass
    def detect(self,image,*args,**kwargs):
        if tuple(self.segs[0])!=tuple(image.shape[1:3]): raise ValueError('SEGS spatial dimensions do not match image')
        return self.segs


def finish(original, enhanced, mask, sharpness, color_match_strength):
    """Approximation: masked RGB mean alignment plus local unsharp filter."""
    if not sharpness and not color_match_strength: return enhanced
    ref=original.to(device=enhanced.device,dtype=enhanced.dtype)
    m=mask.to(device=enhanced.device,dtype=enhanced.dtype)
    if m.ndim==2: m=m.unsqueeze(0)
    if m.ndim!=3 or m.shape[-2:]!=enhanced.shape[1:3]: raise ValueError('Unexpected Impact mask shape')
    m=m.unsqueeze(-1).clamp(0,1)
    n=m.sum((1,2),keepdim=True).clamp_min(1e-6)
    shift=((ref-enhanced)*m).sum((1,2),keepdim=True)/n
    if sharpness:
        x=enhanced.movedim(-1,1)
        blurred=F.avg_pool2d(F.pad(x,(1,1,1,1),mode='replicate'),3,stride=1).movedim(1,-1)
    else: blurred=enhanced
    return (enhanced+m*(color_match_strength*shift+sharpness*(enhanced-blurred))).clamp(0,1)

class AiorbustDetailer:
    @classmethod
    def INPUT_TYPES(cls):
        src=provider('FaceDetailer').INPUT_TYPES()
        req=src['required']; opt=src['optional']
        # Keep serialization widget sequence from the supplied workflow; wildcard is not exposed.
        order='image model clip vae positive negative guide_size guide_size_for max_size seed steps cfg sampler_name scheduler denoise feather noise_mask force_inpaint bbox_threshold bbox_dilation bbox_crop_factor sam_detection_hint sam_dilation sam_threshold sam_bbox_expansion sam_mask_hint_threshold sam_mask_hint_use_negative drop_size cycle'.split()
        required={k:req[k] for k in order}
        required['seed']=('INT',{**req['seed'][1],'control_after_generate':True})
        required['interpolation']=(['bicubic'],{'default':'bicubic','tooltip':'Saved original setting; upstream Impact owns internal resize interpolation.'})
        required['sharpness']=('FLOAT',{'default':0.,'min':0.,'max':2.,'step':0.05})
        required['color_match_strength']=('FLOAT',{'default':1.,'min':0.,'max':1.,'step':0.05})
        for k in ('inpaint_model','noise_mask_feather','tiled_encode','tiled_decode'): required[k]=opt[k]
        optional={'bbox_detector':('BBOX_DETECTOR',),'segs':('SEGS',), **{k:opt[k] for k in ('sam_model_opt','segm_detector_opt','detailer_hook','scheduler_func_opt')}}
        return {'required':required,'optional':optional}
    RETURN_TYPES=('IMAGE','IMAGE','IMAGE','MASK','DETAILER_PIPE','IMAGE')
    RETURN_NAMES=('image','cropped_refined','cropped_enhanced_alpha','mask','detailer_pipe','cnet_images')
    OUTPUT_IS_LIST=(False,True,True,False,False,True)
    FUNCTION='detail'
    CATEGORY='Aiorbust/Compatibility'
    def detail(self,image,model,clip,vae,positive,negative,guide_size,guide_size_for,max_size,seed,steps,cfg,sampler_name,scheduler,denoise,feather,noise_mask,force_inpaint,bbox_threshold,bbox_dilation,bbox_crop_factor,sam_detection_hint,sam_dilation,sam_threshold,sam_bbox_expansion,sam_mask_hint_threshold,sam_mask_hint_use_negative,drop_size,cycle,interpolation,sharpness,color_match_strength,inpaint_model,noise_mask_feather,tiled_encode,tiled_decode,bbox_detector=None,segs=None,sam_model_opt=None,segm_detector_opt=None,detailer_hook=None,scheduler_func_opt=None):
        if interpolation!='bicubic': raise ValueError('Only the saved bicubic setting is supported by this adapter')
        if segs is not None:
            if len(image)!=1: raise ValueError('Explicit SEGS adapter requires single-image input')
            bbox_detector=FixedSegs(segs)
            # The workflow supplies precomputed masks, not another detector.
            sam_model_opt=segm_detector_opt=None
        if bbox_detector is None: raise ValueError('Connect bbox_detector or segs')
        if not hasattr(bbox_detector,'detect'): raise TypeError('Invalid bbox detector')
        # Subpack returns a sentinel for non-segmentation weights.
        if not hasattr(segm_detector_opt,'detect'): segm_detector_opt=None
        fd=provider('FaceDetailer')()
        args=dict(model=model,clip=clip,vae=vae,positive=positive,negative=negative,guide_size=guide_size,guide_size_for=guide_size_for,max_size=max_size,seed=seed,steps=steps,cfg=cfg,sampler_name=sampler_name,scheduler=scheduler,denoise=denoise,feather=feather,noise_mask=noise_mask,force_inpaint=force_inpaint,bbox_threshold=bbox_threshold,bbox_dilation=bbox_dilation,bbox_crop_factor=bbox_crop_factor,sam_detection_hint=sam_detection_hint,sam_dilation=sam_dilation,sam_threshold=sam_threshold,sam_bbox_expansion=sam_bbox_expansion,sam_mask_hint_threshold=sam_mask_hint_threshold,sam_mask_hint_use_negative=sam_mask_hint_use_negative,drop_size=drop_size,bbox_detector=bbox_detector,wildcard='',cycle=cycle,sam_model_opt=sam_model_opt,segm_detector_opt=segm_detector_opt,detailer_hook=detailer_hook,inpaint_model=inpaint_model,noise_mask_feather=noise_mask_feather,scheduler_func_opt=scheduler_func_opt,tiled_encode=tiled_encode,tiled_decode=tiled_decode)
        results=[]; masks=[]; crops=[]; alpha=[]; cnet=[]
        for i, frame in enumerate(image):
            args["seed"]=(seed+i)%(2**64)
            original=frame.unsqueeze(0)
            result,cr,al,mask,pipe,cn=fd.doit(image=original,**args)
            if mask.ndim==2: mask=mask.unsqueeze(0)
            results.append(finish(original,result,mask,sharpness,color_match_strength))
            masks.append(mask); crops.extend(cr); alpha.extend(al); cnet.extend(cn)
        return torch.cat(results),crops,alpha,torch.cat(masks),pipe,cnet
