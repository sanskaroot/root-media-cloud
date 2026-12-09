import http.client,json,os
HTTPSConnection=http.client.HTTPSConnection
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
HOST="127.0.0.1"; PORT=18789; UPSTREAM="api.groq.com"; UP_PATH="/openai/v1/chat/completions"
MODEL="openai/gpt-oss-120b"; DUMMY="root-media-cloud-goose-proxy-dummy-token-v1"; LIMIT=1000000
KEY=os.environ.get("GROQ_API_KEY","")
if not KEY.startswith("gsk_"): raise SystemExit("proxy credential unavailable")
def validate(path,auth,raw):
 if path!="/v1/chat/completions": raise ValueError("path")
 if auth!="Bearer "+DUMMY: raise PermissionError("auth")
 if not raw or len(raw)>LIMIT: raise ValueError("size")
 obj=json.loads(raw)
 if not isinstance(obj,dict) or obj.get("model")!=MODEL: raise ValueError("model")
 return obj
class H(BaseHTTPRequestHandler):
 protocol_version="HTTP/1.1"
 def log_message(self,*a): pass
 def reply(self,status,body):
  self.send_response(status); self.send_header("Content-Type","text/plain"); self.send_header("Content-Length",str(len(body))); self.send_header("Connection","close"); self.end_headers(); self.wfile.write(body)
 def do_GET(self): self.reply(200,b"ok") if self.path=="/healthz" else self.reply(404,b"no")
 def do_POST(self):
  try:
   n=int(self.headers.get("Content-Length","0"))
   if n<=0 or n>LIMIT: return self.reply(413,b"bad size")
   raw=self.rfile.read(n); obj=validate(self.path,self.headers.get("Authorization",""),raw)
   upstream_raw=raw
   messages=obj.get("messages")
   changed=False
   if isinstance(messages,list):
    for message in messages:
     if isinstance(message,dict) and "reasoning_content" in message:
      message.pop("reasoning_content",None); changed=True
   if changed: upstream_raw=json.dumps(obj,separators=(",",":"),ensure_ascii=False).encode("utf-8")
  except PermissionError: return self.reply(401,b"unauthorized")
  except Exception: return self.reply(400,b"invalid request")
  conn=HTTPSConnection(UPSTREAM,timeout=90)
  try:
   print("PROXY_UPSTREAM_REQUEST_STARTED",flush=True)
   conn.request("POST",UP_PATH,body=upstream_raw,headers={"Authorization":"Bearer "+KEY,"Content-Type":"application/json","Accept":"text/event-stream" if obj.get("stream") else "application/json","User-Agent":"root-media-cloud-proxy/1.0"})
   res=conn.getresponse(); print("PROXY_UPSTREAM_RESPONSE_STATUS="+str(res.status),flush=True); self.send_response(res.status); self.send_header("Content-Type",res.getheader("Content-Type","application/json")); self.send_header("Cache-Control","no-store"); self.send_header("Connection","close"); self.end_headers()
   read_chunk=getattr(res,"read1",res.read)
   while True:
    chunk=read_chunk(65536)
    if not chunk: break
    self.wfile.write(chunk); self.wfile.flush()
  except Exception as exc:
   print("PROXY_UPSTREAM_ERROR="+type(exc).__name__,flush=True)
   try: self.reply(502,b"upstream unavailable")
   except Exception: pass
  finally: conn.close(); self.close_connection=True
ThreadingHTTPServer((HOST,PORT),H).serve_forever()
