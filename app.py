"""
LAST EXIT — local narrative game (Flask).

Run:
  cd Mini_Project
  python3 -m venv .venv && source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
  pip install -r requirements.txt
  python app.py

Open http://127.0.0.1:5000

Optional: place a loopable ambient track at static/ambient.mp3 (or .ogg) for atmosphere.
"""

from __future__ import annotations

import json
from pathlib import Path

from flask import Flask, render_template

ROOT = Path(__file__).resolve().parent
STORY_PATH = ROOT / "story.json"

app = Flask(__name__)


def load_story() -> dict:
    with STORY_PATH.open(encoding="utf-8") as f:
        return json.load(f)


@app.route("/")
def index():
    story = load_story()
    return render_template("index.html", story=story)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
