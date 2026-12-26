from __future__ import annotations

import json
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from app.core import Flashcard, StudyTask, build_daily_plan, due_flashcards

TASKS = [
    StudyTask("Review cloud networking notes", "Cloud Computing", 45, priority=5),
    StudyTask("Solve database exercises", "Databases", 60, priority=4),
    StudyTask("Prepare presentation slides", "Software Engineering", 30, priority=3),
]

CARDS = [
    Flashcard("What does IAM stand for?", "Identity and Access Management"),
    Flashcard("Which AWS service provides object storage?", "Amazon S3"),
]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self._json({"status": "ok", "service": "studycloud-assistant"})
            return
        if parsed.path == "/api/plan":
            minutes = int(parse_qs(parsed.query).get("minutes", ["120"])[0])
            plan = build_daily_plan(TASKS, minutes)
            self._json({
                "available_minutes": minutes,
                "tasks": [task.__dict__ | {"due": str(task.due) if task.due else None} for task in plan],
            })
            return
        if parsed.path == "/api/flashcards/due":
            cards = due_flashcards(CARDS, date.today())
            self._json({"cards": [card.__dict__ | {"next_review": str(card.next_review)} for card in cards]})
            return
        if parsed.path == "/":
            self._html()
            return
        self.send_error(404)

    def _json(self, payload: dict) -> None:
        body = json.dumps(payload, indent=2).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _html(self) -> None:
        body = b"""<!doctype html>
<html lang=\"en\"><head><meta charset=\"utf-8\"><title>StudyCloud Assistant</title>
<style>body{font-family:system-ui;max-width:760px;margin:48px auto;padding:0 20px;line-height:1.6}code{background:#eef;padding:2px 6px;border-radius:4px}</style>
</head><body><h1>StudyCloud Assistant</h1>
<p>A student project for planning study sessions and reviewing flashcards with spaced repetition.</p>
<ul><li><code>GET /health</code></li><li><code>GET /api/plan?minutes=120</code></li>
<li><code>GET /api/flashcards/due</code></li></ul></body></html>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
