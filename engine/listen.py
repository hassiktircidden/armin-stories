"""Machine listening check: python3 listen.py  compares voice.wav with tl.json and prints every line that is heard differently.
Needs `pip install sherpa-onnx` and the model folder sherpa-onnx-whisper-base.en (GitHub release asr-models of k2-fsa/sherpa-onnx) in /home/claude/work/asr.
Numbers, names and short forms are often written differently; look only at lines with other WORDS."""
import json,re,sherpa_onnx,soundfile as sf,numpy as np
from scipy.signal import resample_poly
M='/home/claude/work/asr/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'encoder.onnx',decoder=M+'decoder.onnx',tokens=M+'tokens.txt',num_threads=1)
x,sr=sf.read('voice.wav');x=resample_poly(x,2,3).astype(np.float32);S=json.load(open('tl.json'))['segs'];n=lambda s:re.sub('[^a-z ]','',s.lower().replace('é','e')).split()
for i,s in enumerate(S):
    a=x[int((s['t0']-.15)*16000):int((s['t1']+.2)*16000)];st=r.create_stream();st.accept_waveform(16000,np.pad(a,(1600,8000)));r.decode_stream(st)
    if n(st.result.text)!=n(s['text']): print(i,s['spk'],'|',s['text'],'|',st.result.text.strip(),flush=True)
print('ASR END')
