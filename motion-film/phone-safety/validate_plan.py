#!/usr/bin/env python3
import json
from pathlib import Path
p=Path(__file__).with_name("scene-plan.json")
d=json.loads(p.read_text(encoding="utf-8"))
assert d["scene_count"] == 24
assert len(d["scenes"]) == 24
assert d["output"]["width"] == 720 and d["output"]["height"] == 1280
assert d["output"]["fps"] == 30
assert abs(d["output"]["duration_seconds"] - 85.89) < 0.001
cursor=0.0
seen=set()
for s in d["scenes"]:
    assert s["id"] not in seen, s["id"]
    seen.add(s["id"])
    assert abs(s["start"]-cursor) < 0.002, (s["id"],s["start"],cursor)
    assert 2.5 <= s["duration"] <= 5.0, s
    assert abs((s["end"]-s["start"])-s["duration"]) < 0.002, s
    assert s["title"] and s["caption"] and s["accent"].startswith("#")
    cursor=s["end"]
assert abs(cursor-85.89) < 0.002, cursor
all_copy=" ".join(x["title"]+" "+x["caption"] for x in d["scenes"]).lower()
for unsafe in ("causes brain cancer","causes cancer","brain damage","dna टूटता है"):
    assert unsafe not in all_copy, unsafe
assert "1.6 W/kg" in all_copy
print(json.dumps({"result":"PASS","scenes":len(d["scenes"]),"duration_seconds":cursor,"resolution":"720x1280","fps":30,"audio":"silent"},ensure_ascii=False,indent=2))
