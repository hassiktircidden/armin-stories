"""python3 engine/test/build.py NN OUTPUT_FOLDER : turns engine/test/NN.html into OUTPUT_FOLDER/N/index.html (one file, pictures inside). A page without a lesson number gets its folder name as third word: build.py S01 FOLDER pyjamas"""
import base64,io,json,os,re,sys
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));n=sys.argv[1];out=os.path.join(sys.argv[2],sys.argv[3] if len(sys.argv)>3 else str(int(n)))
def w(i,q): o=io.BytesIO();i.save(o,'WEBP',quality=q);return 'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
s=open(f'{H}/{n}.html',encoding='utf-8').read();a=w(Image.open(H+'/armin.png').convert('RGBA').crop((90,125,530,640)),88)
f={k:w(Image.open(f'{H}/pic/{k}.png' if os.path.exists(f'{H}/pic/{k}.png') else f'{H}/../flags/{k}.png').convert('RGB').resize((320,240)),80) for k in re.findall(r"(\w\w):'",re.search(r'const N=\{(.*?)\}',s).group(1))} if '@FLAGS@' in s else {}
s=s.replace('@HI@',a).replace('@OK@',a).replace('@FLAGS@',json.dumps(f));os.makedirs(out,exist_ok=True);open(out+'/index.html','w',encoding='utf-8').write(s);print(out,len(s))
