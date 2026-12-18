"""
=============================================================================
[BASELINE] Daisy Local Web Studio — Hardened Server Template (PJ11–PJ99)
=============================================================================
หน้าที่:
- เทมเพลตเซิร์ฟเวอร์ Python ThreadingHTTPServer มาตรฐานสำหรับโปรเจกต์ PJ11–PJ99
- รองรับ Atomic JSON Write + threading.Lock() ป้องกันไฟล์เสียหาย
- ป้องกัน Path Traversal ด้วย _is_safe_subpath (Whitelist เฉพาะ /css/ และ /js/)
- รองรับ Soft Delete ลง data/_trash.json และ Smart HTTP Cache Headers
=============================================================================
"""

import os
import sys
import json
import tempfile
import mimetypes
import threading
import urllib.parse
import http.server
from datetime import datetime

SERVER_DIR = os.path.dirname(os.path.abspath(__file__))
if SERVER_DIR not in sys.path:
    sys.path.insert(0, SERVER_DIR)

CONFIG_PATH = os.path.join(SERVER_DIR, "config.json")
DATA_DIR = os.path.join(SERVER_DIR, "data")
TRASH_PATH = os.path.join(DATA_DIR, "_trash.json")

# ปรับเลขพอร์ตตั้งต้นตามสูตร 8800 + PJ_NUMBER (เช่น PJ51 -> 8851)
DEFAULT_PORT = 8899

# Lock กลางสำหรับป้องกันการเขียนไฟล์ JSON ชนกันข้าม Thread
DATA_LOCK = threading.Lock()

# โฟลเดอร์ Static ที่อนุญาตให้เข้าถึงผ่าน HTTP เท่านั้น
ALLOWED_STATIC_DIRS = {
    "/css/": os.path.realpath(os.path.join(SERVER_DIR, "css")),
    "/js/": os.path.realpath(os.path.join(SERVER_DIR, "js")),
}


def load_config() -> dict:
    """โหลดค่าตั้งต้นจาก config.json (ถ้าไม่มีให้คืนค่า default)"""
    if not os.path.exists(CONFIG_PATH):
        return {"port": DEFAULT_PORT, "host": "127.0.0.1", "name": "Daisy Local Studio"}
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json_atomic(target_path: str, payload, lock: threading.Lock = None):
    """บันทึกไฟล์ JSON แบบ Atomic (mkstemp -> os.replace) ป้องกันไฟล์พังกลางทาง"""
    target_dir = os.path.dirname(os.path.abspath(target_path))
    os.makedirs(target_dir, exist_ok=True)

    def _write():
        fd, tmp_path = tempfile.mkstemp(prefix=".tmp_", suffix=".json", dir=target_dir)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, indent=2)
            os.replace(tmp_path, target_path)
        except Exception:
            if os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except OSError:
                    pass
            raise

    if lock is not None:
        with lock:
            _write()
    else:
        _write()


def append_to_trash(record: dict, source_file: str):
    """ย้ายรายการที่ลบเข้า data/_trash.json แบบ Soft Delete (ห้ามลบถาวร)"""
    entry = {
        "deleted_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "source_file": source_file,
        "record": record,
    }
    with DATA_LOCK:
        items = []
        if os.path.exists(TRASH_PATH):
            try:
                with open(TRASH_PATH, "r", encoding="utf-8") as f:
                    items = json.load(f)
            except Exception:
                items = []
        if not isinstance(items, list):
            items = []
        items.append(entry)
        save_json_atomic(TRASH_PATH, items)


def _is_safe_subpath(allowed_dir: str, target_path: str) -> bool:
    """ตรวจสอบ Path Traversal ให้แน่ใจว่าไฟล์อยู่ภายในโฟลเดอร์ที่อนุญาตเท่านั้น"""
    try:
        real_allowed = os.path.realpath(allowed_dir)
        real_target = os.path.realpath(target_path)
        return os.path.commonpath([real_allowed, real_target]) == real_allowed
    except ValueError:
        return False


CONFIG = load_config()
PORT = int(CONFIG.get("port", DEFAULT_PORT))
HOST = str(CONFIG.get("host", "127.0.0.1"))


class StudioServerHandler(http.server.BaseHTTPRequestHandler):
    """ตัวจัดการ HTTP Request สำหรับ REST API (/api/*) และไฟล์ Static ที่อนุญาต"""

    def log_message(self, format, *args):
        # ลดเสียงรบกวนใน console จากการ polling /api/status หรือ /api/health
        if args and isinstance(args[0], str) and ("/api/status" in args[0] or "/api/health" in args[0]):
            return
        super().log_message(format, *args)

    def _send_json(self, payload: dict, status_code: int = 200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.end_headers()
        self.wfile.write(body)

    def _read_body_json(self) -> dict:
        try:
            length = int(self.headers.get("Content-Length", 0))
            if length > 0:
                raw = self.rfile.read(length).decode("utf-8")
                return json.loads(raw)
        except Exception:
            pass
        return {}

    def _serve_file(self, abs_path: str, is_media: bool = False):
        """ส่งไฟล์ Static พร้อม Smart Cache Headers"""
        if not os.path.isfile(abs_path):
            self.send_error(404, "File not found")
            return
        ctype, _ = mimetypes.guess_type(abs_path)
        with open(abs_path, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", ctype or "application/octet-stream")
        self.send_header("Content-Length", str(len(data)))
        if is_media:
            self.send_header("Cache-Control", "public, max-age=604800, immutable")
        else:
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        # 1. หน้าแรก (index.html)
        if path in ("/", "/index.html"):
            self._serve_file(os.path.join(SERVER_DIR, "index.html"))
            return

        # 2. ไฟล์ Static เฉพาะโฟลเดอร์ที่ Whitelist (/css/, /js/)
        for prefix, allowed_dir in ALLOWED_STATIC_DIRS.items():
            if path.startswith(prefix):
                rel = urllib.parse.unquote(path[len(prefix):])
                target = os.path.join(allowed_dir, rel)
                if not _is_safe_subpath(allowed_dir, target):
                    self.send_error(403, "Forbidden")
                    return
                self._serve_file(target)
                return

        # 3. REST API GET Routes
        if path == "/api/health":
            self._send_json({
                "ok": True,
                "name": CONFIG.get("name", "Daisy Local Studio"),
                "port": PORT,
            })
            return

        self._send_json({"ok": False, "error": "Not found"}, status_code=404)

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        _body = self._read_body_json()

        # [PATCH] เพิ่มเส้นทาง POST /api/* ของโปรเจกต์ที่นี่
        self._send_json({"ok": False, "error": f"Unknown endpoint: {path}"}, status_code=404)


def run_server():
    """เริ่มรัน ThreadingHTTPServer บน 127.0.0.1:<PORT>"""
    os.makedirs(DATA_DIR, exist_ok=True)
    server = http.server.ThreadingHTTPServer((HOST, PORT), StudioServerHandler)
    print(f"[Studio] Listening on http://{HOST}:{PORT}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[Studio] Shutting down...")
        server.server_close()


if __name__ == "__main__":
    run_server()
