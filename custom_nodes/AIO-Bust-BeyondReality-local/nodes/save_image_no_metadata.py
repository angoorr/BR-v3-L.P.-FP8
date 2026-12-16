"""Independent image output node using ComfyUI path conventions and Pillow."""
import os
import numpy as np
from PIL import Image
import folder_paths

class SaveImageNoMetadataNode:
    @classmethod
    def INPUT_TYPES(cls):
        return {'required':{'images':('IMAGE',),'filename_prefix':('STRING',{'default':'clean'}),'format':(['PNG','JPEG','WEBP'],{'default':'JPEG'}),'quality':('INT',{'default':100,'min':1,'max':100})}}
    RETURN_TYPES=()
    FUNCTION='save'
    OUTPUT_NODE=True
    CATEGORY='Aiorbust/Compatibility'
    def save(self,images,filename_prefix,format,quality):
        if format not in {'PNG','JPEG','WEBP'}: raise ValueError('Unsupported format')
        if not 1<=quality<=100: raise ValueError('Quality outside range')
        ext={'PNG':'png','JPEG':'jpg','WEBP':'webp'}[format]
        root=folder_paths.get_output_directory()
        directory,stem,counter,subfolder,_=folder_paths.get_save_image_path(filename_prefix,root,images.shape[2],images.shape[1])
        if os.path.commonpath([os.path.realpath(root),os.path.realpath(directory)])!=os.path.realpath(root): raise ValueError('Output outside ComfyUI output directory')
        results=[]
        for i,tensor in enumerate(images):
            data=np.clip(tensor.detach().cpu().numpy()*255,0,255).astype(np.uint8)
            im=Image.fromarray(data)
            if format=='JPEG': im=im.convert('RGB')
            opts={'quality':quality} if format!='PNG' else {'compress_level':4}
            if format=='JPEG': opts['subsampling']=0
            while True:
                name=f'{stem.replace("%batch_num%",str(i))}_{counter:05}_.{ext}'
                path=os.path.join(directory,name); counter+=1
                try: fh=open(path,'xb'); break
                except FileExistsError: continue
            try:
                with fh: im.save(fh,format=format,**opts)
            except Exception:
                os.unlink(path); raise
            results.append({'filename':name,'subfolder':subfolder,'type':'output'})
        return {'ui':{'images':results}}
