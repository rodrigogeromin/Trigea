"""Local authenticated queue. Run on Windows alongside SketchUp."""
import json, os, secrets, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from collections import deque

TOKEN = os.environ.get("TRIGEA_TOKEN", "")
LOCK = threading.Lock()
QUEUE = deque()
JOBS = {}
ALLOWED = {"model_info", "selection", "entities", "create_boxes", "create_component", "resize_box"}
class Handler(BaseHTTPRequestHandler):
    def reply(self, status, value):
        body = json.dumps(value).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_POST(self):
        if not secrets.compare_digest(self.headers.get("Authorization", ""), "Bearer " + TOKEN):
            return self.reply(401, {"error":"unauthorized"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 1048576:
                raise ValueError("invalid length")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("object required")
            with LOCK:
                now = time.monotonic()
                for key in list(JOBS):
                    if now - JOBS[key]["time"] > 600:
                        del JOBS[key]
                if self.path == "/submit":
                    if data.get("op") not in ALLOWED or len(JOBS) >= 100:
                        raise ValueError("unsupported operation or queue full")
                    key = secrets.token_hex(16)
                    JOBS[key] = {"state":"queued","time":now,"request":data}
                    QUEUE.append(key)
                    result = {"id":key}
                elif self.path == "/poll":
                    result = {}
                    while QUEUE:
                        key = QUEUE.popleft()
                        job = JOBS.get(key)
                        if job and job["state"] == "queued":
                            job["state"] = "running"
                            result = {"id":key, **job["request"]}
                            break
                elif self.path == "/result":
                    job = JOBS.get(data.get("id"))
                    if not job or job["state"] != "running":
                        raise ValueError("unknown or inactive job")
                    job.update(state="done", result=data.get("result"))
                    result = {"ok":True}
                elif self.path == "/status":
                    job = JOBS.get(data.get("id"))
                    result = {"state":"unknown"} if not job else {k:v for k,v in job.items() if k in ("state","result")}
                else:
                    return self.reply(404, {"error":"not found"})
            self.reply(200, result)
        except (ValueError, TypeError, KeyError) as exc:
            self.reply(400, {"error":str(exc)})
if __name__ == "__main__":
    if len(TOKEN) < 32:
        raise SystemExit("Set TRIGEA_TOKEN to a random secret of at least 32 characters")
    ThreadingHTTPServer(("127.0.0.1",8765), Handler).serve_forever()
