"""Measures how loud each recording is over time and writes src/voices.json, which shapes the forest on the homepage.
Run it after adding or changing a recording: python3 scripts/voices.py (needs ffmpeg and numpy)."""
import json,subprocess,glob,os,numpy as np
out={}
for f in sorted(glob.glob('public/audio/*.mp3')):
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
    n=len(x)//320;e=np.sqrt((x[:n*320].reshape(n,320)**2).mean(1))
    e=e/e.max();k=np.where(e>.04)[0];e=e[max(0,k[0]-1):k[-1]+2]
    p=np.interp(np.linspace(0,len(e)-1,32),np.arange(len(e)),e)**.6
    out[os.path.basename(f)[:-4]]=[round(float(v),2) for v in p]
json.dump(out,open('src/voices.json','w'),separators=(',',':'))
