"""Independent adapter; requires public ComfyUI-SPEED."""
import nodes
from comfy.k_diffusion import sampling

class AiorbustSpeedHDSampler:
    @classmethod
    def INPUT_TYPES(cls):
        samplers=sorted(k[7:] for k in dir(sampling) if k.startswith('sample_') and k[7:] not in {'dpm_fast','dpm_adaptive','lcm'})
        return {'required': {'base_sampler': (samplers, {'default':'euler_ancestral'}), 'transform': (['dct','dwt','fft'], {'default':'dwt'}), 'mode': (['delta_optimal','manual'],), 'model_preset': (['flux','wan21','custom'], {'default':'custom'}), 'scales': ('STRING',{'default':'0.5,1.0'}), 'delta': ('FLOAT',{'default':0.01,'min':0.0001,'max':0.5,'step':0.001}), 'manual_sigmas': ('STRING',{'default':'0.85'}), 'spectrum_A': ('FLOAT',{'default':203.615097,'min':0.,'max':1e6,'step':0.001}), 'spectrum_beta': ('FLOAT',{'default':1.37,'min':0.,'max':10.,'step':0.001}), 'seed': ('INT',{'default':0,'min':0,'max':2**31-1,'control_after_generate':True})}}
    RETURN_TYPES=('SAMPLER',)
    RETURN_NAMES=('sampler',)
    FUNCTION='build'
    CATEGORY='Aiorbust/Compatibility'
    def build(self,base_sampler,transform,mode,model_preset,scales,delta,manual_sigmas,spectrum_A,spectrum_beta,seed):
        cls=nodes.NODE_CLASS_MAPPINGS.get('SamplerSPEED')
        if cls is None: raise RuntimeError('Install public ComfyUI-SPEED first; no KSampler fallback.')
        args=dict(base_sampler=base_sampler,transform=transform,mode=mode,model_preset=model_preset,scales=scales,delta=delta,manual_sigmas=manual_sigmas,spectrum_A=spectrum_A,spectrum_beta=spectrum_beta,seed=seed)
        out=cls.execute(**args)
        values=getattr(out,'args',out)
        if not isinstance(values,(tuple,list)) or len(values)!=1: raise RuntimeError('Unexpected upstream SPEED output')
        return (values[0],)
