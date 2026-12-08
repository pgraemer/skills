#!/usr/bin/env python3
"""Serves the talk folder plus a status endpoint the demo agent reports to.

POST /report  form fields: stage (reset|ticket|prototype|pr|done), note (free text),
              ticket / prototype / pr (the URL or absolute path of that result)
GET  /status  -> {"seq": n, "stage": 0..4, "note": "...", "results": {...}}; the deck
              and prompter poll it
POST /open    form field: what (ticket|prototype|pr); opens that result on this machine
"""
import json
import subprocess
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs

# stage N means step N is running; 4 means the pull request is open
STAGES = {"reset": 0, "ticket": 1, "prototype": 2, "pr": 3, "done": 4}
NOTE_MAX = 160
RESULTS = ("ticket", "prototype", "pr")
state = {"seq": 0, "stage": 0, "note": "", "results": {}}


def openable(target):
    return target.startswith(("http://", "https://")) or (
        target.startswith("/") and Path(target).exists()
    )


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] == "/status":
            self.send_json(state)
        else:
            super().do_GET()

    def do_POST(self):
        length = min(int(self.headers.get("Content-Length") or 0), 4096)
        fields = parse_qs(self.rfile.read(length).decode("utf-8", "replace"))
        if self.path == "/report":
            self.report(fields)
        elif self.path == "/open":
            self.open_result(fields.get("what", [""])[0])
        else:
            self.send_error(404)

    def open_result(self, what):
        target = state["results"].get(what, "")
        if not openable(target):
            self.send_error(404, "no openable result for: " + what)
            return
        # The speaker opens results from the prompter, so nothing covers the shared deck unasked.
        # The prototype goes to Chrome; ticket and pull request to the default browser.
        chrome = ["open", "-a", "Google Chrome", target]
        if what != "prototype" or subprocess.run(chrome, check=False).returncode:
            subprocess.run(["open", target], check=False)
        self.send_json({"opened": what})

    def report(self, fields):
        stage = fields.get("stage", [""])[0]
        note = " ".join(fields.get("note", [""])[0].split())[:NOTE_MAX]
        if stage and stage not in STAGES:
            self.send_error(400, "stage must be one of: " + ", ".join(STAGES))
            return
        if stage:
            state["stage"] = STAGES[stage]
        if note or stage == "reset":
            state["note"] = note
        if stage == "reset":
            state["results"] = {}
        for name in RESULTS:
            target = fields.get(name, [""])[0].strip()
            if target:
                state["results"][name] = target
        state["seq"] += 1
        print(
            "report: stage=%s note=%s results=%s"
            % (state["stage"], state["note"], state["results"]),
            flush=True,
        )
        self.send_json(state)

    def send_json(self, body):
        data = json.dumps(body).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def end_headers(self):
        # A reload must always get the current deck and prompter, never a cached copy.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):
        """Silent: both windows poll /status every second."""


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8042
    handler = partial(Handler, directory=str(Path(__file__).resolve().parent))
    ThreadingHTTPServer(("127.0.0.1", port), handler).serve_forever()
