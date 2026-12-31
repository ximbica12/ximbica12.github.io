"""Compare PNG silhouettes at equal height, allowing horizontal translation."""
import argparse,json
from pathlib import Path
import numpy as np
from PIL import Image,ImageOps

def mask(path):
    with Image.open(path) as im:
        if im.width*im.height>16000000:
            raise ValueError('Use a smaller image')
        im=ImageOps.exif_transpose(im)
        if 'A' in im.getbands() and im.getchannel('A').getextrema()[0]<128:
            channel=im.getchannel('A')
        elif im.mode in ('1','L') and im.convert('L').getextrema()==(0,255):
            channel=im.convert('L')
        else:
            raise ValueError('Supply transparent PNG or white-on-black grayscale mask')
        binary=channel.point(lambda x:255 if x>=128 else 0)
        box=binary.getbbox()
        if not box or box==(0,0,im.width,im.height) and binary.getextrema()[0]==255:
            raise ValueError('Empty or entirely filled mask')
        crop=binary.crop(box)
        if crop.height<16 or crop.width<4 or crop.width>6*crop.height:
            raise ValueError('Use a larger subject or a less panoramic view')
        width=max(1,round(256*crop.width/crop.height))
        return np.asarray(crop.resize((width,256),Image.Resampling.NEAREST))>0

def compare(ref,model,out):
    a,b=mask(ref),mask(model)
    # Align by overlap. Keep holes and aspect ratio, never stretch one axis.
    w=a.shape[1]+b.shape[1]+4
    def place(m):
        arr=np.zeros((256,w),bool)
        left=(w-m.shape[1])//2
        arr[:,left:left+m.shape[1]]=m
        return arr
    x,y=place(a),place(b)
    scores=np.fft.irfft((np.fft.rfft(x)*np.fft.rfft(y).conj()).sum(axis=0),n=w)
    shift=int(scores.argmax())
    if shift>w//2:
        shift-=w
    y=np.roll(y,shift,axis=1)
    union=x|y
    delta=x^y
    bands=[]
    for i in range(8):
        s=slice(i*32,(i+1)*32)
        bands.append(dict(top_percent=i*12.5,missing_px=int((x[s]&~y[s]).sum()),excess_px=int((y[s]&~x[s]).sum())))
    report=dict(iou=float((x&y).sum()/union.sum()),height_px=256,reference_aspect=a.shape[1]/256,
                model_aspect=b.shape[1]/256,shift_px=shift,different_px=int(delta.sum()),bands=bands)
    rgb=np.full((256,w,3),(22,32,44),dtype=np.uint8)
    rgb[x&y]=(215,225,231)
    rgb[x&~y]=(255,151,58)
    rgb[y&~x]=(57,213,229)
    cols=np.flatnonzero(union.any(axis=0))
    out=Path(out)
    out.mkdir(parents=True,exist_ok=False)
    ImageOps.expand(Image.fromarray(rgb[:,cols[0]:cols[-1]+1]),12,(22,32,44)).save(out/'overlay.png')
    (out/'shape.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('reference','model','output'):
        p.add_argument(name)
    a=p.parse_args()
    compare(a.reference,a.model,a.output)
