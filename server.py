import traceback
from copy import error
import ctypes
import json
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import traceback

from BackEnd.ai_engine import AIEngine

# Windows system interfaces
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)


class FILETIME(ctypes.Structure):
    _fields_ = [
        ("dwLowDateTime", ctypes.c_uint32),
        ("dwHighDateTime", ctypes.c_uint32)
    ]


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [
        ("dwLength", ctypes.c_uint32),
        ("dwMemoryLoad", ctypes.c_uint32),
        ("ullTotalPhys", ctypes.c_uint64),
        ("ullAvailPhys", ctypes.c_uint64),
        ("ullTotalPageFile", ctypes.c_uint64),
        ("ullAvailPageFile", ctypes.c_uint64),
        ("ullTotalVirtual", ctypes.c_uint64),
        ("ullAvailVirtual", ctypes.c_uint64),
        ("ullAvailExtendedVirtual", ctypes.c_uint64)
    ]


previous_cpu = None
ai_engine = AIEngine()
print("AI ENGINE FILE:", AIEngine.generate_response.__code__.co_filename)
print("AI ENGINE MODULE:", AIEngine.__module__)


def filetime_value(value):
    return (value.dwHighDateTime << 32) | value.dwLowDateTime


def get_cpu_usage():
    global previous_cpu

    idle = FILETIME()
    kernel = FILETIME()
    user = FILETIME()

    success = kernel32.GetSystemTimes(
        ctypes.byref(idle),
        ctypes.byref(kernel),
        ctypes.byref(user)
    )

    if not success:
        return None

    current = (
        filetime_value(idle),
        filetime_value(kernel),
        filetime_value(user)
    )

    if previous_cpu is None:
        previous_cpu = current
        return 0.0

    idle_delta = current[0] - previous_cpu[0]
    kernel_delta = current[1] - previous_cpu[1]
    user_delta = current[2] - previous_cpu[2]

    previous_cpu = current

    total = kernel_delta + user_delta

    if total <= 0:
        return 0.0

    usage = 100 * (total - idle_delta) / total
    return round(max(0, min(100, usage)), 1)


def get_system_data():
    memory = MEMORYSTATUSEX()
    memory.dwLength = ctypes.sizeof(MEMORYSTATUSEX)

    if not kernel32.GlobalMemoryStatusEx(ctypes.byref(memory)):
        raise ctypes.WinError(ctypes.get_last_error())

    total_ram = memory.ullTotalPhys / (1024 ** 3)
    available_ram = memory.ullAvailPhys / (1024 ** 3)
    used_ram = total_ram - available_ram

    return {
        "cpu_percent": get_cpu_usage(),
        "ram_percent": memory.dwMemoryLoad,
        "ram_used_gb": round(used_ram, 2),
        "ram_total_gb": round(total_ram, 2),
        "status": "ONLINE"
    }


class JarvisHandler(SimpleHTTPRequestHandler):

    def __init__(self, *args, **kwargs):
        super().__init__(
            *args,
            directory=str(Path(__file__).parent / "frontend"),
            **kwargs
        )

    def send_json(self, status_code, data):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def do_GET(self):

        if self.path == "/api/system":
            try:
                self.send_json(200, get_system_data())
            except Exception as error:
                self.send_json(500, {"error": str(error)})

            return

        super().do_GET()

    def do_POST(self):

        if self.path == "/api/chat":
            try:
                content_length = int(self.headers.get("Content-Length", 0))

                if content_length <= 0 or content_length > 1_000_000:
                    self.send_json(400, {"error": "Invalid message size."})
                    return

                body = self.rfile.read(content_length)
                data = json.loads(body.decode("utf-8"))

                message = data.get("message", "")

                if not isinstance(message, str):
                    self.send_json(400, {"error": "Message must be text."})
                    return

                reply = ai_engine.generate_response(message)

                self.send_json(200, {"reply": reply})

            except (json.JSONDecodeError, UnicodeDecodeError):
                self.send_json(400, {"error": "Invalid JSON request."})
            except Exception as error:
                print("\nJARVIS CHAT ERROR:", flush=True)
                traceback.print_exc()

                self.send_json(500, {
                    "error": str(error),
                    "details": traceback.format_exc()
            })

            return

        self.send_json(404, {"error": "Endpoint not found."})


if __name__ == "__main__":
    server = ThreadingHTTPServer(
        ("127.0.0.1", 8000),
        JarvisHandler
    )

    print("JARVIS BACKEND ONLINE")
    print("Dashboard: http://localhost:8000")
    print("System API: http://localhost:8000/api/system")
    print("Chat API: http://localhost:8000/api/chat")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nJARVIS backend shutting down.")
        server.server_close()
