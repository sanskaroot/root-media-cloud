#!/usr/bin/env python3
"""Resumable YouTube upload with a GitHub-committed idempotency ledger."""
from __future__ import annotations
import base64, json, os, re, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
import requests
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

API = "https://api.github.com"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def fail(message: str) -> None:
    print(f"::error::{message}")
    raise SystemExit(1)

def required(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        fail(f"Missing required environment value: {name}")
    return value

def gh_headers(token: str) -> dict:
    return {"Accept":"application/vnd.github+json","Authorization":f"Bearer {token}","X-GitHub-Api-Version":"2022-11-28"}

def ledger_path(request_id: str) -> str:
    return f"upload-ledger/youtube/{request_id}.json"

def check_ledger(repo: str, branch: str, path: str, token: str):
    url=f"{API}/repos/{repo}/contents/{quote(path,safe='/')}"
    r=requests.get(url,headers=gh_headers(token),params={"ref":branch},timeout=30)
    if r.status_code==404: return None
    if r.status_code!=200: fail(f"Could not check upload ledger (HTTP {r.status_code}).")
    try: return json.loads(base64.b64decode(r.json()["content"]).decode("utf-8"))
    except Exception: fail("Existing upload ledger entry is unreadable; refusing duplicate upload.")

def save_ledger(repo: str, branch: str, path: str, token: str, record: dict) -> None:
    url=f"{API}/repos/{repo}/contents/{quote(path,safe='/')}"
    body=json.dumps(record,ensure_ascii=False,indent=2)+"\n"
    payload={"message":f"Record YouTube upload {record['request_id']}","content":base64.b64encode(body.encode()).decode(),"branch":branch}
    r=requests.put(url,headers=gh_headers(token),json=payload,timeout=30)
    if r.status_code not in (200,201):
        fail(f"Video uploaded but ledger commit failed (HTTP {r.status_code}); reconcile before retrying.")

def main() -> None:
    video=Path(required("VIDEO_FILE"))
    request_id=required("REQUEST_ID")
    release_tag=required("RELEASE_TAG")
    asset_name=required("ASSET_NAME")
    title=required("VIDEO_TITLE")
    description=os.environ.get("VIDEO_DESCRIPTION","")
    category=os.environ.get("CATEGORY_ID","27").strip()
    privacy=os.environ.get("PRIVACY_STATUS","private").strip().lower()
    publish_at=os.environ.get("PUBLISH_AT","").strip()
    confirmation=os.environ.get("PUBLIC_CONFIRMATION","").strip()
    kids=os.environ.get("MADE_FOR_KIDS","false").lower()=="true"

    if not re.fullmatch(r"[A-Za-z0-9-]{8,64}",request_id): fail("Invalid request_id.")
    if not video.is_file() or video.stat().st_size<1_000_000: fail("Video missing or unexpectedly small.")
    if video.suffix.lower()!=".mp4": fail("Only MP4 files are accepted.")
    with video.open("rb") as f: header=f.read(12)
    if len(header)<12 or header[4:8]!=b"ftyp": fail("Selected file has no valid MP4 ftyp signature.")
    if not title or len(title)>100: fail("YouTube title must contain 1-100 characters.")
    if privacy not in {"private","unlisted","public"}: fail("Unsupported privacy status.")
    if publish_at:
        try: scheduled=datetime.fromisoformat(publish_at.replace("Z","+00:00"))
        except ValueError: fail("publish_at must be RFC3339/ISO-8601 with timezone.")
        if scheduled.tzinfo is None or scheduled<=datetime.now(timezone.utc): fail("publish_at must be a future timestamp with timezone.")
        if confirmation!="APPROVE_PUBLIC_PUBLISH": fail("Scheduled publication requires explicit public confirmation.")
    if privacy=="public" and confirmation!="APPROVE_PUBLIC_PUBLISH": fail("Public upload requires explicit public confirmation.")
    if os.environ.get("DRY_RUN","true").lower()=="true":
        print(f"DRY_RUN_SUCCESS: validated {asset_name} ({video.stat().st_size} bytes), release={release_tag}, title_length={len(title)}, privacy={privacy}. No YouTube API call was made.")
        return

    client_id=required("YOUTUBE_CLIENT_ID")
    client_secret=required("YOUTUBE_CLIENT_SECRET")
    refresh_token=required("YOUTUBE_REFRESH_TOKEN")
    gh_token=required("GITHUB_TOKEN")
    repo=required("GITHUB_REPOSITORY")
    branch=required("GITHUB_DEFAULT_BRANCH")
    path=ledger_path(request_id)
    prior=check_ledger(repo,branch,path,gh_token)
    if prior:
        print(f"IDEMPOTENT_SKIP: already recorded; video ID={prior.get('video_id','unknown')}")
        print(prior.get("video_url",""))
        return

    tags=[t.strip() for t in os.environ.get("VIDEO_TAGS","").split(",") if t.strip()]
    credentials=Credentials(token=None,refresh_token=refresh_token,token_uri="https://oauth2.googleapis.com/token",client_id=client_id,client_secret=client_secret,scopes=SCOPES)
    youtube=build("youtube","v3",credentials=credentials,cache_discovery=False)
    status={"privacyStatus":privacy,"selfDeclaredMadeForKids":kids}
    if publish_at:
        status["privacyStatus"]="private"
        status["publishAt"]=datetime.fromisoformat(publish_at.replace("Z","+00:00")).astimezone(timezone.utc).isoformat().replace("+00:00","Z")
    body={"snippet":{"title":title,"description":description,"tags":tags,"categoryId":category},"status":status}
    media=MediaFileUpload(str(video),chunksize=8*1024*1024,resumable=True,mimetype="video/mp4")
    req=youtube.videos().insert(part="snippet,status",body=body,media_body=media,notifySubscribers=True)
    response=None
    while response is None:
        _,response=req.next_chunk(num_retries=5)
        if response: print("YouTube upload transfer completed.")
    video_id=response.get("id")
    if not video_id: fail("YouTube API returned no video ID.")
    record={"request_id":request_id,"video_id":video_id,"video_url":f"https://www.youtube.com/watch?v={video_id}","release_tag":release_tag,"asset_name":asset_name,"title":title,"privacy_status":status["privacyStatus"],"publish_at":status.get("publishAt"),"uploaded_at":datetime.now(timezone.utc).isoformat(),"made_for_kids":kids}
    save_ledger(repo,branch,path,gh_token,record)
    summary=os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary,"a",encoding="utf-8") as f:
            f.write("## YouTube upload completed\n")
            f.write(f"- Video: {record['video_url']}\n- Title: {title}\n- Visibility: {status['privacyStatus']}\n- Request ID: {request_id}\n")
    print(f"UPLOAD_SUCCESS: {record['video_url']}")
    print(f"LEDGER_RECORDED: {path}")

if __name__=="__main__": main()
