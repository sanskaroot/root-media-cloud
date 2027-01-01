#!/usr/bin/env python3
"""Normalize whisper.cpp token timestamps into word-timed Hindi captions."""
from __future__ import annotations
import argparse, json, re
from pathlib import Path

def _seconds(value):
    if isinstance(value, (int, float)):
        return float(value) / 1000.0 if value > 1000 else float(value)
    if isinstance(value, str):
        value=value.strip()
        if value.endswith("ms"): return float(value[:-2])/1000.0
        if re.fullmatch(r"\d+(?:\.\d+)?", value): return float(value)
        match=re.fullmatch(r"(\d+):(\d{2}):(\d{2})[,.](\d{1,3})", value)
        if match:
            hours, minutes, seconds, millis=match.groups()
            return int(hours)*3600+int(minutes)*60+int(seconds)+int(millis.ljust(3,"0"))/1000.0
    raise ValueError(f"unsupported timestamp: {value!r}")

def normalize_tokens(payload):
    """Accept whisper.cpp JSON transcription segments with token timestamps."""
    segments=payload.get("transcription", payload.get("segments"))
    if not isinstance(segments, list): raise ValueError("missing transcription/segments array")
    words=[]
    for seg in segments:
        tokens=seg.get("tokens", [])
        if not isinstance(tokens, list): raise ValueError("segment tokens must be an array")
        current=None
        for token in tokens:
            raw=str(token.get("text", ""))
            if not raw.strip() or raw.strip() == "[BLANK_AUDIO]": continue
            ts=token.get("timestamps", {})
            offsets=token.get("offsets", {})
            if ts.get("from") is not None and ts.get("to") is not None:
                a,b=_seconds(ts["from"]),_seconds(ts["to"])
            elif token.get("start") is not None and token.get("end") is not None:
                a,b=_seconds(token["start"]),_seconds(token["end"])
            elif offsets.get("from") is not None and offsets.get("to") is not None:
                # whisper.cpp offsets are always integer milliseconds, even below 1000.
                a,b=float(offsets["from"])/1000.0,float(offsets["to"])/1000.0
            else:
                continue
            if a < 0 or b <= a: raise ValueError(f"invalid token interval: {a}, {b}")
            boundary=raw[0].isspace()
            piece=raw.strip()
            # Attach punctuation-only tokens to the preceding word.
            punctuation_only=not any(ch.isalnum() or ord(ch) >= 0x0900 for ch in piece)
            if boundary and current:
                words.append(current); current=None
            if current is None:
                current={"start":round(a,3),"end":round(b,3),"text":piece}
            else:
                current["end"]=round(max(current["end"],b),3)
                current["text"]+=piece
            if punctuation_only and current and len(current["text"]) > len(piece):
                pass
        if current: words.append(current)
    for left,right in zip(words,words[1:]):
        if right["start"] < left["start"]: raise ValueError("non-monotonic word timestamps")
    return {"schema_version":"1.0.0","language":"hi","segments":words}

def stamp(seconds, comma=False):
    ms=max(0,round(seconds*1000))
    h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{m:02d}:{s:02d}{',' if comma else '.'}{ms:03d}"

def write_srt(data):
    return "".join(f"{i}\n{stamp(w['start'],True)} --> {stamp(w['end'],True)}\n{w['text']}\n\n" for i,w in enumerate(data["segments"],1))

def write_vtt(data):
    return "WEBVTT\n\n"+"".join(f"{stamp(w['start'])} --> {stamp(w['end'])}\n{w['text']}\n\n" for w in data["segments"])

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input",type=Path); p.add_argument("--json",type=Path,required=True)
    p.add_argument("--srt",type=Path); p.add_argument("--vtt",type=Path)
    a=p.parse_args()
    normalized=normalize_tokens(json.loads(a.input.read_text(encoding="utf-8")))
    a.json.write_text(json.dumps(normalized,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    if a.srt: a.srt.write_text(write_srt(normalized),encoding="utf-8")
    if a.vtt: a.vtt.write_text(write_vtt(normalized),encoding="utf-8")

if __name__=="__main__": main()
