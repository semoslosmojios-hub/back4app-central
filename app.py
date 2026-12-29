import os, subprocess, threading, time, json
from http.server import BaseHTTPRequestHandler, HTTPServer
start=time.time(); log=[]
def run():
    while True:
        try:
            out=subprocess.check_output(["curl","-s","-o","/dev/null","-w","%{speed_download}","https://speed.cloudflare.com/__down?bytes=25000000"],timeout=60).decode()
            log.append({"t":time.time(),"mbps":float(out)*8/1e6})
        except Exception as e: log.append({"t":time.time(),"error":str(e)})
        time.sleep(300)
threading.Thread(target=run,daemon=True).start()
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body=json.dumps({"ok":True,"uptime":time.time()-start,"ffmpeg":subprocess.check_output(["ffmpeg","-version"]).decode().splitlines()[0],"speed":log[-5:]}).encode()
        self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self,*a): pass
HTTPServer(("0.0.0.0",int(os.environ.get("PORT",8080))),H).serve_forever()
