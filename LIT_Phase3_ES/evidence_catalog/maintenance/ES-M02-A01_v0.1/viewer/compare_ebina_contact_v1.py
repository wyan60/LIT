#!/usr/bin/env python3
"""Offline similarity of Ebina images vs historical contact sheet in column 1.
This does not establish equality of original files; it tests whether renderings strongly agree.
No images are exported. No acceptance threshold imposed."""
import argparse,csv,io,json,pathlib,zipfile
import numpy as np
from PIL import Image
from scipy.signal import fftconvolve

def corr_max(hay,needle):
    t=needle-needle.mean()
    w=np.ones(t.shape,dtype=float)
    numerator=fftconvolve(hay,t[::-1,::-1],mode='valid')
    ss=fftconvolve(hay*hay,w,mode='valid')-fftconvolve(hay,w,mode='valid')**2/w.size
    denom=np.sqrt(np.maximum(ss,1e-8)*np.sum(t*t))
    return float(np.max(numerator/denom))
def main():
    ap=argparse.ArgumentParser();ap.add_argument('input_dir',type=pathlib.Path);ap.add_argument('--out',type=pathlib.Path,required=True);a=ap.parse_args()
    with zipfile.ZipFile(a.input_dir/'ES-M02_collection_audit_20261221.zip') as z:
        r=list(csv.DictReader(io.StringIO(z.read('image_manifest.csv').decode('utf-8-sig'))))
        thumbs = Image.open(io.BytesIO(z.read('ordered_contact_sheet.jpg'))).convert('L')
    # Contact sheet 6 equal-width columns and 16 rows, with title and labels.
    # Crop entire first column; scan 16 overlapping vertical windows, not chosen candidate images.
    W,H=thumbs.size
    first=np.asarray(thumbs,dtype=float)[:,:W//6]
    h=(H-70)/16
    windows=[first[max(0,round(70+(i-1)*h)-35):min(H,round(70+i*h)+35)] for i in range(1,17)]
    outcomes=[]
    with zipfile.ZipFile(a.input_dir/'ES-M02_Ebina_05.zip') as z:
        for x in json.loads(z.read('manifest.json')):
            stem=pathlib.Path(x['original']).stem
            match=[y['provisional_image_id'] for y in r if pathlib.Path(y['filename']).stem==stem]
            im=Image.open(io.BytesIO(z.read(x['id']))).convert('L')
            scores=np.full(16,-1.,dtype=float)
            # Fixed search around the observed contact sheet thumbnail width, no quality threshold.
            for width in range(270,291,2):
                ht=round(width*im.height/im.width)
                n=np.asarray(im.resize((width,ht),Image.Resampling.LANCZOS),dtype=float)
                for i,w in enumerate(windows):
                    if w.shape[0]>=n.shape[0] and w.shape[1]>=n.shape[1]:
                        scores[i]=max(scores[i],corr_max(w,n))
            order=np.argsort(scores)[::-1]
            outcomes.append(dict(ebina_id=x['id'],manifest_match=match,
                                 highest_contact_sheet_row=f'C01-R{int(order[0])+1:02d}',highest_ncc=float(scores[order[0]]),
                                 runner_up_row=f'C01-R{int(order[1])+1:02d}',runner_up_ncc=float(scores[order[1]]),
                                 top_row_matches_manifest=f'C01-R{int(order[0])+1:02d}' in match))
    result=dict(method='maximum grayscale normalized cross-correlation over candidate resize widths 270..290 px and all first-column rows; contact sheet JPEG derivative, not original file equality',matches=outcomes,score_threshold=None)
    a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
