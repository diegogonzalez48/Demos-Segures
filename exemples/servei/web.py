#!/usr/bin/env python3
"""Un web de joguina per practicar demos: només escolta en aquest equip.

    python3 web.py obert      /admin el veu tothom (malament)
    python3 web.py tancat     /admin demana una clau (bé)
"""
import http.server
import os
import sys

MODE = sys.argv[1] if len(sys.argv) > 1 else "tancat"
PORT = int(os.environ.get("PORT", "8080"))
if MODE not in ("obert", "tancat"):
    sys.exit(__doc__)


class Web(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        clau = os.environ.get("CLAU_ADMIN", "")
        permis = clau and self.headers.get("X-Clau") == clau
        if self.path == "/":
            codi, text = 200, "Benvingut a empresa.lab"
        elif self.path != "/admin":
            codi, text = 404, "No hi és"
        elif MODE == "obert" or permis:
            codi, text = 200, "Tauler d'administracio"
        else:
            codi, text = 403, "Prohibit"
        cos = (text + "\n").encode()
        self.send_response(codi)
        self.send_header("Content-Length", str(len(cos)))
        self.end_headers()
        self.wfile.write(cos)

    def log_message(self, *_):
        pass


http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Web).serve_forever()
