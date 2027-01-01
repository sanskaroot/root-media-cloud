#!/usr/bin/env python3
import argparse,hashlib,json,math
from pathlib import Path
from PIL import Image,ImageDraw,ImageStat
def main():
 p=argparse.ArgumentParser();p.add_argument("--assets",required=True);p.add_argument("--out",required=True);a=p.parse_args()
 files=sorted(Path(a.assets).glob("*.png"));records=[];thumbs=[]
 for f in files:
  raw=f.read_bytes()
  with Image.open(f) as im: im.verify()
  with Image.open(f) as im:
   im=im.convert("RGB");w,h=im.size;var=sum(ImageStat.Stat(im).var)/3
   t=im.copy();t.thumbnail((220,124));thumbs.append((f.name,t.copy()))
   records.append({"filename":f.name,"sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw),"width":w,"height":h,"variance":round(var,2),"integrity":"PASS","review_status":"needs_human_visual_review"})
 seen={};dupes=[]
 for r in records:
  if r["sha256"] in seen:dupes.append([seen[r["sha256"]],r["filename"]])
  else:seen[r["sha256"]]=r["filename"]
 out=Path(a.out);out.mkdir(parents=True,exist_ok=True);cols=4;cw,ch=250,160
 sheet=Image.new("RGB",(cols*cw,math.ceil(len(thumbs)/cols)*ch),(12,18,25));d=ImageDraw.Draw(sheet)
 for i,(name,im) in enumerate(thumbs):
  x=i%cols*cw+15;y=i//cols*ch+8;sheet.paste(im,(x,y));d.text((x,y+128),name[:35],fill=(240,230,210))
 sheet.save(out/"contact-sheet.jpg",quality=88)
 report={"schema_version":"1.0.0","asset_count":len(records),"integrity_pass":all(x["integrity"]=="PASS" for x in records),"duplicate_sha256_pairs":dupes,"human_visual_review_required":True,"assets":records}
 (out/"image-review.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
 print(json.dumps({"assets":len(records),"integrity":"PASS","duplicates":len(dupes)}))
 if len(records)!=43:raise SystemExit("expected 43 unique PNGs")
if __name__=="__main__":main()
