import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import DEFAULTS, OUTPUT_KEYS, calculate, demo_values, input_map, values_from_object
from .web import PAGE
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def _send(self,code,body,ctype):
        data=body.encode(); self.send_response(code); self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path=="/": self._send(200,PAGE,"text/html; charset=utf-8")
        elif self.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":"ara1614","porta":16140}),"application/json")
        elif self.path=="/api/demo": self._send(200,json.dumps({"input":input_map(DEFAULTS),"values":demo_values(),"keys":OUTPUT_KEYS}),"application/json")
        else: self._send(404,"not found","text/plain")
    def do_POST(self):
        if self.path!="/api/calculate": self._send(404,"not found","text/plain"); return
        try:
            body=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))))
            v=values_from_object(body)
            self._send(200,json.dumps({"values":calculate(v),"keys":OUTPUT_KEYS}),"application/json")
        except Exception as e: self._send(400,str(e),"text/plain")
def serve():
    print("http://127.0.0.1:16140")
    ThreadingHTTPServer(("127.0.0.1",16140),Handler).serve_forever()
