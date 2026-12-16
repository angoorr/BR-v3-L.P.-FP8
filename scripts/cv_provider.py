"""Rewrite only audited wheel dependency declarations for the single cv2 provider."""
from pathlib import Path
import subprocess,sys,tempfile

RULES={
    "ultralytics":"Requires-Dist: opencv-python>=4.6.0",
    "albumentationsx":"Requires-Dist: opencv-python-headless>=4.9.0.80",
    "albucore":"Requires-Dist: opencv-python-headless>=4.9.0.80",
}
with tempfile.TemporaryDirectory() as directory:
    tmp=Path(directory)
    source_root=Path(sys.argv[1]) if len(sys.argv)>1 else Path("/tmp/source-wheels")
    output=Path(sys.argv[2]) if len(sys.argv)>2 else Path("/tmp/compatible-wheels")
    output.mkdir()
    for name,old in RULES.items():
        source,=source_root.glob(name+"-*.whl")
        subprocess.run([sys.executable,"-m","wheel","unpack",str(source),"-d",str(tmp)],check=True)
        installed,=tmp.glob(name+"-*")
        metadata,=installed.glob("*.dist-info/METADATA")
        data=metadata.read_text(encoding="utf-8")
        if data.splitlines().count(old)!=1:
            raise RuntimeError(f"{name}: audited OpenCV requirement has shifted")
        metadata.write_text(data.replace(old,"Requires-Dist: opencv-contrib-python==4.13.0.92"),encoding="utf-8")
        subprocess.run([sys.executable,"-m","wheel","pack",str(installed),"-d",str(output)],check=True)
