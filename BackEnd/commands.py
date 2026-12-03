
import time
import ctypes
import subprocess
from unittest import result
import webbrowser
from datetime import datetime
from ctypes import wintypes


def press_volume_key(key):
    user32 = ctypes.windll.user32
    user32.keybd_event(key, 0, 0, 0)
    user32.keybd_event(key, 0, 2, 0)


def open_run_dialog():
    user32 = ctypes.windll.user32
    user32.keybd_event(0x5B, 0, 0, 0)
    user32.keybd_event(0x52, 0, 0, 0)
    user32.keybd_event(0x52, 0, 2, 0)
    user32.keybd_event(0x5B, 0, 2, 0)

def show_desktop():
    user32 = ctypes.windll.user32

    # Press Windows + D
    user32.keybd_event(0x5B, 0, 0, 0)
    user32.keybd_event(0x44, 0, 0, 0)

    # Release D and Windows
    user32.keybd_event(0x44, 0, 2, 0)
    user32.keybd_event(0x5B, 0, 2, 0)



def type_test_message():
    """Open Notepad and type a test message using Windows SendInput."""
    import ctypes
    import subprocess
    import time
    from ctypes import wintypes

    # Windows input structures
    ULONG_PTR = ctypes.c_size_t

    class MOUSEINPUT(ctypes.Structure):
        _fields_ = [
            ("dx", wintypes.LONG),
            ("dy", wintypes.LONG),
            ("mouseData", wintypes.DWORD),
            ("dwFlags", wintypes.DWORD),
            ("time", wintypes.DWORD),
            ("dwExtraInfo", ULONG_PTR)
        ]

    class KEYBDINPUT(ctypes.Structure):
        _fields_ = [
            ("wVk", wintypes.WORD),
            ("wScan", wintypes.WORD),
            ("dwFlags", wintypes.DWORD),
            ("time", wintypes.DWORD),
            ("dwExtraInfo", ULONG_PTR)
        ]

    class HARDWAREINPUT(ctypes.Structure):
        _fields_ = [
            ("uMsg", wintypes.DWORD),
            ("wParamL", wintypes.WORD),
            ("wParamH", wintypes.WORD)
        ]

    class INPUT_UNION(ctypes.Union):
        _fields_ = [
            ("mi", MOUSEINPUT),
            ("ki", KEYBDINPUT),
            ("hi", HARDWAREINPUT)
        ]

    class INPUT(ctypes.Structure):
        _anonymous_ = ("u",)
        _fields_ = [
            ("type", wintypes.DWORD),
            ("u", INPUT_UNION)
        ]

    user32 = ctypes.WinDLL("user32", use_last_error=True)

    user32.SendInput.argtypes = [
        wintypes.UINT,
        ctypes.POINTER(INPUT),
        ctypes.c_int
    ]
    user32.SendInput.restype = wintypes.UINT

    # Open Notepad
    subprocess.Popen(["notepad.exe"])
    time.sleep(2)

    # Find and activate Notepad
    hwnd = user32.FindWindowW("Notepad", None)

    if not hwnd:
        raise RuntimeError("Notepad window not found.")

    user32.ShowWindow(hwnd, 5)
    user32.SetForegroundWindow(hwnd)
    time.sleep(1)

    message = "Hello! I am JARVIS. Keyboard control is working."

    # Type each character
    for character in message:
        event = INPUT()
        event.type = 1  # INPUT_KEYBOARD

        event.ki = KEYBDINPUT(
            0,
            ord(character),
            0x0004,  # KEYEVENTF_UNICODE
            0,
            0
        )

        result = user32.SendInput(
            1, ctypes.byref(event), ctypes.sizeof(INPUT)
        )

        if result != 1:
            raise ctypes.WinError(ctypes.get_last_error())

        event.ki.dwFlags = 0x0004 | 0x0002

        result = user32.SendInput(
            1, ctypes.byref(event), ctypes.sizeof(INPUT)
        )

        if result != 1:
            raise ctypes.WinError(ctypes.get_last_error())

        time.sleep(0.01)

    print("JARVIS: Keyboard typing completed.")





def switch_window(window_title):
    import ctypes
    import time

    user32 = ctypes.WinDLL("user32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

    HWND = ctypes.c_void_p
    DWORD = ctypes.c_ulong
    BOOL = ctypes.c_bool

    found = []

    CALLBACK = ctypes.WINFUNCTYPE(BOOL, HWND, ctypes.c_void_p)

    user32.GetWindowTextLengthW.argtypes = [HWND]
    user32.GetWindowTextLengthW.restype = ctypes.c_int

    user32.GetWindowTextW.argtypes = [
        HWND, ctypes.c_wchar_p, ctypes.c_int
    ]
    user32.GetWindowTextW.restype = ctypes.c_int

    user32.IsWindowVisible.argtypes = [HWND]
    user32.IsWindowVisible.restype = BOOL

    user32.GetWindowThreadProcessId.argtypes = [
        HWND, ctypes.POINTER(DWORD)
    ]
    user32.GetWindowThreadProcessId.restype = DWORD

    user32.ShowWindow.argtypes = [HWND, ctypes.c_int]
    user32.BringWindowToTop.argtypes = [HWND]
    user32.SetForegroundWindow.argtypes = [HWND]
    user32.SetForegroundWindow.restype = BOOL
    user32.SetActiveWindow.argtypes = [HWND]

    user32.GetForegroundWindow.restype = HWND

    kernel32.GetCurrentThreadId.restype = DWORD
    current_thread = kernel32.GetCurrentThreadId()

    user32.AttachThreadInput.argtypes = [
        DWORD, DWORD, BOOL
    ]
    user32.AttachThreadInput.restype = BOOL

    @CALLBACK
    def callback(hwnd, lParam):
        if user32.IsWindowVisible(hwnd):
            length = user32.GetWindowTextLengthW(hwnd)
            buffer = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(hwnd, buffer, length + 1)

            if window_title.lower() in buffer.value.lower():
                found.append(hwnd)
                return False

        return True

    user32.EnumWindows.argtypes = [CALLBACK, ctypes.c_void_p]
    user32.EnumWindows(callback, None)

    if not found:
        return False

    hwnd = found[0]

    user32.ShowWindow(hwnd, 9)

    kernel32.GetCurrentThreadId.restype = DWORD
    target_thread = user32.GetWindowThreadProcessId(hwnd, None)

    foreground = user32.GetForegroundWindow()
    foreground_thread = (
        user32.GetWindowThreadProcessId(foreground, None)
        if foreground else 0
    )

    attached = []

    for thread_id in set([current_thread, target_thread, foreground_thread]):
        if thread_id and thread_id != current_thread:
            if user32.AttachThreadInput(current_thread, thread_id, True):
                attached.append(thread_id)

    try:
        user32.BringWindowToTop(hwnd)
        user32.SetForegroundWindow(hwnd)
        user32.SetActiveWindow(hwnd)
        time.sleep(0.2)
    finally:
        for thread_id in attached:
            user32.AttachThreadInput(current_thread, thread_id, False)

    return user32.GetForegroundWindow() == hwnd

maximized_windows = []

def maximize_active_window():
    user32 = ctypes.windll.user32
    hwnd = user32.GetForegroundWindow()

    if hwnd:
        result = user32.ShowWindow(hwnd, 3)
        maximized_windows.append(hwnd)
        return True

    return False

minimized_windows = []

def show_desktop():
    global minimized_windows

    user32 = ctypes.windll.user32
    minimized_windows.clear()

    callback_type = ctypes.WINFUNCTYPE(
        ctypes.c_bool, wintypes.HWND, wintypes.LPARAM
    )

    def callback(hwnd, lParam):
        if user32.IsWindowVisible(hwnd) and not user32.IsIconic(hwnd):
            minimized_windows.append(hwnd)
            user32.ShowWindow(hwnd, 6)
        return True

    callback_func = callback_type(callback)
    user32.EnumWindows(callback_func, 0)


def restore_windows():
    global minimized_windows

    user32 = ctypes.windll.user32

    for hwnd in minimized_windows:
        if user32.IsWindow(hwnd):
            user32.ShowWindow(hwnd, 9)

minimized_windows.clear()
def minimize_active_window():
    user32 = ctypes.windll.user32
    hwnd = user32.GetForegroundWindow()
    if hwnd:
        user32.ShowWindow(hwnd, 6)

def close_active_window():
    user32 = ctypes.windll.user32
    hwnd = user32.GetForegroundWindow()

    if hwnd:
        user32.PostMessageW(hwnd, 0x0010, 0, 0)  # WM_CLOSE
        return True

    return False

def process_command(command: str) -> str:
    command = command.lower().strip().rstrip(".,!?")

    if not command:
        return "I didn't hear a command."

    if command.startswith("open "):
        app_name = command.replace("open ", "", 1).strip().rstrip(".,!?")

        websites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "github": "https://github.com"
        }

        applications = {
            "calculator": "calc.exe",
            "calc": "calc.exe",
            "paint": "mspaint.exe",
            "notepad": "notepad.exe",
            "settings": "ms-settings:",
            "file explorer": "explorer.exe",
            "explorer": "explorer.exe"
        }
        if app_name == "downloads":
            subprocess.Popen("explorer shell:Downloads")
            return "Opening Downloads."
        if app_name == "documents":
            subprocess.Popen("explorer shell:Documents")
            return "Opening Documents."
        if app_name == "desktop":
            subprocess.Popen("explorer shell:Desktop")
            return "Opening Desktop."
        if app_name in websites:
            webbrowser.open_new_tab(websites[app_name])
            return f"Opening {app_name}."
        if app_name == "settings":
            subprocess.Popen("start ms-settings:", shell=True)
            return "Opening Windows Settings."

        if app_name in applications:
            subprocess.Popen(applications[app_name])
            return f"Opening {app_name}."

        return f"I don't know how to open {app_name} yet."
    
    elif command in ["show desktop", "minimize all windows"]:
        minimize_active_window()
        return "Minimizing all windows."

    elif command in ["close window", "close active window"]:
        if close_active_window():
            return "Closing active window."
        else:
            return "Failed to close active window."
        
    elif command in ["maximize window","max window","maximize active window"]:
        if maximize_active_window():
            return "Maximizing active window."
        else:
            return "Failed to maximize active window."

    elif command in ["restore windows", "restore desktop"]:
        restore_windows()
        return "Restoring windows."
    
    elif command.startswith("switch to "):
        app_name = command.replace("switch to ", "", 1).strip().rstrip(".,!?")

        windows = {
            "notepad": "Notepad",
            "paint": "Paint",
            "calculator": "Calculator",
            "calc": "Calculator"
        }

        if app_name not in windows:
            return f"I don't know that window: {app_name}."

        if switch_window(windows[app_name]):
            return f"Switching to {app_name}."

        return f"I couldn't find the {app_name} window."

    elif any(word in command for word in ["hello", "hi jarvis", "hey jarvis"]):
        return "Hello. JARVIS systems are ready."

    elif any(phrase in command for phrase in [
        "type test message",
        "type text message",
        "type text messages",
        "type a test message",
        "type a text message",
        "type a text messages"
    ]):
        try:
            type_test_message()
            return "Typing test message."
        except Exception as error:
            print("Typing error:", error)
            return f"I couldn't type the message: {error}"

    
    elif command.startswith("close "):
        app_name = command.replace("close ", "", 1).strip().rstrip(".,!?")

        applications = {
            "notepad": "notepad.exe",
            "paint": "mspaint.exe",
            "calculator": "CalculatorApp.exe",
            "calc": "CalculatorApp.exe",
            "settings": "ms-settings:",
            "file explorer": "explorer.exe",
            "explorer": "explorer.exe"

        }

        if app_name in applications:
            try:
                subprocess.run(
                    ["taskkill", "/IM", applications[app_name], "/T", "/F"],
                    capture_output=True,
                    text=True,
                    check=True
                )
                return f"Closing {app_name}."
            except subprocess.CalledProcessError:
                return f"I couldn't find an open {app_name} window."

        return f"I don't know how to close {app_name} yet."




    elif any(phrase in command for phrase in [
        "volume up", "increase volume", "raise volume"
    ]):
        press_volume_key(0xAF)
        return "Increasing system volume."

    elif any(phrase in command for phrase in [
        "volume down", "decrease volume", "lower volume"
    ]):
        press_volume_key(0xAE)
        return "Decreasing system volume."

    elif any(phrase in command for phrase in [
        "mute volume", "mute sound", "unmute volume", "unmute sound"
    ]):
        press_volume_key(0xAD)
        return "Toggling system mute."

    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    elif "date" in command or "today" in command:
        current_date = datetime.now().strftime("%A, %d %B %Y")
        return f"Today is {current_date}."

    elif "what is your purpose" in command:
        return "My purpose is to assist you with information, computer operations, and intelligent tasks."

    else:
        return "I understand your request, but I don't know how to handle it yet. Type help to see my available commands."
