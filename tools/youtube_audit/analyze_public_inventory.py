#!/usr/bin/env python3
"""Analyze a public YouTube uploads inventory JSON without downloading media."""
import argparse, collections, json, math, re
from pathlib import Path
HASHTAG_RE = re.compile(r"(?<!\\w)#([\\w]+)", re.UNICODE)

def analyze(payload):
    videos = payload.get("videos", [])
    ids = [v.get("video_id") for v in videos if v.get("video_id")]
    durations = [v["duration_seconds"] for v in videos if isinstance(v.get("duration_seconds"), (int, float))]
    views = [v["view_count"] for v in videos if isinstance(v.get("view_count"), (int, float))]
    dates = [v.get("upload_date") for v in videos if v.get("upload_date")]
    def median(xs):
        xs = sorted(xs); n = len(xs)
        return None if not n else (xs[n//2] if n % 2 else (xs[n//2-1]+xs[n//2])/2)
    def pct(xs, p):
        xs=sorted(xs)
        if not xs: return None
        pos=(len(xs)-1)*p; lo=math.floor(pos); hi=math.ceil(pos)
        return xs[lo] if lo==hi else xs[lo]*(hi-pos)+xs[hi]*(pos-lo)
    bands={"<=60 sec":lambda x:x<=60,"61-180 sec":lambda x:60<x<=180,
           "181-600 sec":lambda x:180<x<=600,"601-1800 sec":lambda x:600<x<=1800,
           ">1800 sec":lambda x:x>1800}
    duration_bands={}
    for name,pred in bands.items():
        subset=[v for v in videos if isinstance(v.get("duration_seconds"),(int,float)) and pred(v["duration_seconds"])]
        sv=[v["view_count"] for v in subset if isinstance(v.get("view_count"),(int,float))]
        duration_bands[name]={"videos":len(subset),"median_views":median(sv),"mean_views":sum(sv)/len(sv) if sv else None}
    tags=collections.Counter(t.lower() for v in videos for t in HASHTAG_RE.findall(v.get("title") or ""))
    top=sorted(videos,key=lambda v:v.get("view_count") or 0,reverse=True)[:20]
    return {
      "row_count":len(videos),"unique_video_ids":len(set(ids)),"duplicate_ids":len(ids)-len(set(ids)),
      "upload_dates_present":len(dates),"timestamp_present":sum(v.get("timestamp") is not None for v in videos),
      "duration_present":len(durations),"duration_missing":len(videos)-len(durations),
      "likes_present":sum(v.get("like_count") is not None for v in videos),
      "comments_present":sum(v.get("comment_count") is not None for v in videos),
      "view_count_present":len(views),"zero_view_rows":sum(x==0 for x in views),
      "view_sum_extractor_values":sum(views),"view_median":median(views),"view_mean":sum(views)/len(views) if views else None,
      "view_p90":pct(views,.90),"view_p95":pct(views,.95),"duration_median_seconds":median(durations),
      "duration_mean_seconds":sum(durations)/len(durations) if durations else None,
      "duration_bands":duration_bands,"top_videos_by_extractor_view_count":top,
      "top_title_hashtags":tags.most_common(30),"retrieved_at":payload.get("retrieved_at"),
      "channel":payload.get("channel",{}),"source":payload.get("source",{}),
      "inventory_complete":payload.get("complete"),"expected_playlist_count":payload.get("expected_playlist_count"),
      "errors":payload.get("errors",[])
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input_json",type=Path)
    p.add_argument("--output",type=Path,default=Path("public-inventory-analysis.json"))
    a=p.parse_args()
    result=analyze(json.loads(a.input_json.read_text(encoding="utf-8")))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")
    print(json.dumps({k:result[k] for k in ("row_count","unique_video_ids","duplicate_ids","upload_dates_present","duration_present","view_median","view_p90","inventory_complete")},ensure_ascii=False))
if __name__=="__main__": main()
