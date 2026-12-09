"""Starta en lokal bidragsassistent med Python 3 och Ollama."""
import json
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

ROOT = Path(__file__).resolve().parent
OLLAMA = "http://127.0.0.1:11434"
CLIENT = build_opener(ProxyHandler({}))
RULES = (ROOT / "Assistentunderlag.txt").read_text(encoding="utf-8").strip()


def ollama(path, data=None, timeout=10):
    body = None if data is None else json.dumps(data).encode()
    request = Request(OLLAMA + path, data=body, headers={"Content-Type": "application/json"})
    with CLIENT.open(request, timeout=timeout) as response:
        return json.load(response)


def local_models():
    models = ollama("/api/tags")["models"]
    return sorted(m["name"] for m in models if not m.get("remote_model")
                  and not m.get("remote_host") and "cloud" not in m["name"].lower())


def chat(data):
    model = data.get("model")
    if model not in local_models():
        raise ValueError("Välj en installerad lokal textmodell.")
    history = data.get("messages")
    if not isinstance(history, list) or not history or len(history) % 2 == 0:
        raise ValueError("Dialogen saknar en fråga.")
    for i, item in enumerate(history):
        role = "assistant" if i % 2 else "user"
        if not isinstance(item, dict) or item.get("role") != role or not isinstance(item.get("content"), str) or not item["content"].strip():
            raise ValueError("Ett meddelande i dialogen saknar giltig text.")
    # Underlaget instruerar en startreplik. Den visas redan i användargränssnittet.
    messages = [{"role": "system", "content": RULES}, {"role": "assistant", "content": "Redo"}]
    messages.extend({"role": m["role"], "content": m["content"]} for m in history)
    # App 0.2: tankeläget stängs av så att svaret hamnar i message.content.
    result = ollama("/api/chat", {"model": model, "messages": messages, "stream": False,
                                  "think": False, "options": {"temperature": 0.2}}, timeout=300)
    content = result["message"]["content"]
    if not isinstance(content, str) or not content.strip():
        raise ValueError("Modellen gav ett tomt svar. Försök igen eller välj en annan textmodell.")
    return {"answer": content, "model": result["model"]}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send_data(self, status, data, mime="application/json"):
        body = data if isinstance(data, bytes) else json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def authorized(self):
        host = "127.0.0.1:" + str(self.server.server_port)
        if self.headers.get("Host") == host and self.headers.get("Origin", "http://" + host) == "http://" + host:
            return True
        self.send_data(403, {"error": "Öppna adressen som visas i startfönstret."})
        return False

    def do_GET(self):
        if not self.authorized():
            return
        if self.path == "/":
            self.send_data(200, (ROOT / "index.html").read_bytes(), "text/html")
        elif self.path == "/models":
            self.handle_call(lambda: {"models": local_models()})
        else:
            self.send_data(404, {})

    def do_POST(self):
        if not self.authorized():
            return
        if self.path != "/chat":
            self.send_data(404, {})
            return
        if self.headers.get_content_type() != "application/json":
            self.send_data(415, {"error": "Ogiltigt meddelandeformat."})
            return
        def respond():
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 500000:
                raise ValueError("Dialogen är för lång eller tom. Starta ett nytt ärende.")
            payload = json.loads(self.rfile.read(size))
            if not isinstance(payload, dict):
                raise ValueError("Ogiltigt meddelande.")
            return chat(payload)
        self.handle_call(respond)

    def handle_call(self, action):
        try:
            self.send_data(200, action())
        except HTTPError as exc:
            self.send_data(502, {"error": "Ollama kunde inte slutföra anropet (HTTP %s). Kontrollera modellvalet och ledigt minne." % exc.code})
        except (URLError, TimeoutError, ConnectionError):
            self.send_data(503, {"error": "Ollama svarar inte. Starta Ollama och försök igen. En långsam modell kan behöva längre tid."})
        except (KeyError, ValueError) as exc:
            self.send_data(400, {"error": str(exc)})


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        url = "http://127.0.0.1:" + str(server.server_port)
        print("Bidragsassistenten: " + url + "\nAvsluta med Ctrl+C.", flush=True)
        threading.Timer(0.3, webbrowser.open, args=(url,)).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
