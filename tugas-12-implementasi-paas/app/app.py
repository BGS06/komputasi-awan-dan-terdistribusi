"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "Yang Penting Happy"


@app.route("/")
def index():
    # TODO 1: kembalikan response yang menampilkan NAMA_KELOMPOK dan
    # waktu server saat ini (datetime.datetime.now()).
    now = datetime.datetime.now()
    waktu_server = now.strftime("%Y-%m-%d %H:%M:%S")
    return (
        "<!doctype html>"
        "<html lang='id'>"
        "<head><meta charset='utf-8'><title>Tugas 12 - PaaS FoodGo</title>"
        "<style>"
        "body{font-family:system-ui,-apple-system,sans-serif;max-width:640px;margin:48px auto;padding:0 20px;line-height:1.6;color:#1f2937;}"
        ".card{border:1px solid #e5e7eb;border-radius:10px;padding:24px;background:#f9fafb;}"
        "h1{margin-top:0;font-size:1.5rem;}"
        "code{background:#e5e7eb;padding:2px 6px;border-radius:4px;}"
        "</style></head>"
        "<body>"
        "<div class='card'>"
        "<h1>Tugas 12 — Implementasi PaaS (FoodGo)</h1>"
        f"<p><strong>Kelompok:</strong> {NAMA_KELOMPOK}</p>"
        f"<p><strong>Waktu Server:</strong> {waktu_server}</p>"
        "<p><strong>Endpoint Health Check:</strong> <a href='/health'><code>/health</code></a></p>"
        "</div>"
        "</body></html>"
    )


@app.route("/health")
def health():
    # TODO 2: kembalikan JSON status sehat, mis. {"status": "ok", "timestamp": ...}
    now = datetime.datetime.now()
    return jsonify({
        "status": "ok",
        "kelompok": NAMA_KELOMPOK,
        "timestamp": now.isoformat(),
    })


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)