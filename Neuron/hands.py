import ctypes
import json
import os
import shutil
import time
import webbrowser
from datetime import datetime
from urllib.parse import quote_plus
import psutil
import pyautogui
import pyperclip

import browser
import screen

MEMORY_FILE = os.path.join(os.path.dirname(__file__), "neuron_memory.json")

LOG_FILE = os.path.join(os.path.dirname(__file__), "neuron_actions.log")


def _log(action: str, detail: str) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {action}: {detail}\n")


# main.py replaces this with a spoken yes/no question. Default: refuse.
confirm = lambda question: False

APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "chrome": "chrome.exe",
    "cmd": "cmd.exe",
    "vscode": "code",
    "vs code": "code",
    "explorer": "explorer.exe",
    "file explorer": "explorer.exe",
    "paint": "mspaint.exe",
}


def open_app(app_name: str) -> str:
    """Opens a Windows application such as notepad, calculator, chrome, cmd, vscode, explorer, or paint."""
    target = APPS.get(app_name.lower().strip())
    if not target:
        return f"{app_name} is not in the allowed app list."
    try:
        os.startfile(shutil.which(target) or target)
    except OSError as e:
        _log("open_app_error", str(e))
        return f"Failed to open {app_name}: {e}"
    _log("open_app", f"Opened {app_name} ({target})")
    return f"Successfully opened {app_name}."


def control_volume(action: str) -> str:
    """Controls system volume. action must be 'up', 'down', or 'mute'."""
    action = action.lower().strip()
    if action == "up":
        for _ in range(5):
            pyautogui.press("volumeup")
    elif action == "down":
        for _ in range(5):
            pyautogui.press("volumedown")
    elif action == "mute":
        pyautogui.press("volumemute")
    else:
        return "Invalid volume action. Use up, down, or mute."
    _log("control_volume", action)
    return f"Volume {action} executed."


def search_web(query: str) -> str:
    """Searches Google in Neuron's browser for the given query."""
    browser.goto(f"https://www.google.com/search?q={quote_plus(query)}")
    _log("search_web", query)
    return f"Searching Google for {query}."


def youtube_search(query: str) -> str:
    """Searches YouTube and lists the top videos by number. Call play_video to start one."""
    titles = browser.youtube_search(query)
    _log("youtube_search", query)
    return "Results: " + "; ".join(f"{i}. {t}" for i, t in enumerate(titles[:5], 1))


def play_video(number: int) -> str:
    """Plays the video with this number (starting at 1) from the last YouTube search."""
    _log("play_video", str(number))
    return browser.play(int(number))


def click_on_screen(target: str) -> str:
    """Clicks anything visible on screen, described in words, e.g. 'the subscribe button'."""
    found = screen.locate(target)
    if not found.get("found"):
        return f"I cannot see {target} on the screen."
    if found.get("risky", True) and not confirm(f"Click {target}? Say yes or no."):
        return "Cancelled by the user."
    pyautogui.click(*screen.to_pixels(found["box"]))
    _log("click_on_screen", target)
    return f"Clicked {target}."


def scroll(direction: str) -> str:
    """Scrolls the active window. direction is 'up' or 'down'."""
    pyautogui.scroll(600 if direction == "up" else -600)
    return f"Scrolled {direction}."


SAFE_KEYS = {"playpause", "nexttrack", "prevtrack", "f", "esc", "tab", "alt+left",
             "alt+tab", "ctrl+t", "ctrl+w", "ctrl+l", "win+d", "pagedown", "pageup"}


def press_keys(keys: str) -> str:
    """Presses a key or shortcut: playpause, nexttrack, prevtrack, f, esc, tab, enter,
    alt+left, alt+tab, ctrl+t, ctrl+w, ctrl+l, win+d, pagedown, pageup."""
    keys = keys.lower().replace(" ", "")
    if keys == "enter":
        if not confirm("Press enter? Say yes or no."):
            return "Cancelled by the user."
    elif keys not in SAFE_KEYS:
        return f"{keys} is not an allowed shortcut."
    pyautogui.hotkey(*keys.split("+"))
    _log("press_keys", keys)
    return "Done."


def recall() -> list[str]:
    """Returns facts the user asked Neuron to remember."""
    try:
        with open(MEMORY_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return []


def remember(fact: str) -> str:
    """Saves a fact about the user for future sessions, when they ask you to remember it."""
    facts = recall() + [fact]
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(facts[-50:], f, ensure_ascii=False)
    return "Remembered."


def take_screenshot() -> str:
    """Takes a screenshot and saves it to the user's Desktop."""
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    filename = f"neuron_screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    path = os.path.join(desktop, filename)
    pyautogui.screenshot(path)
    _log("take_screenshot", path)
    return f"Screenshot saved to {path}."


def get_system_status() -> str:
    """Returns current CPU usage, RAM usage, and battery percentage."""
    cpu = psutil.cpu_percent(interval=0.5)
    ram = psutil.virtual_memory().percent
    battery = psutil.sensors_battery()
    if battery:
        status = f"CPU: {cpu}%, RAM: {ram}%, Battery: {battery.percent}% ({'charging' if battery.power_plugged else 'discharging'})"
    else:
        status = f"CPU: {cpu}%, RAM: {ram}%"
    _log("get_system_status", status)
    return status


def lock_screen() -> str:
    """Locks the Windows laptop screen."""
    if not confirm("Lock the screen? Say yes or no."):
        return "Cancelled by the user."
    _log("lock_screen", "Locked workstation")
    ctypes.windll.user32.LockWorkStation()
    return "Screen locked."


def type_text(text: str) -> str:
    """Types the given text into the currently active window."""
    text = " ".join(text.splitlines())  # no line breaks, so nothing gets submitted
    if not confirm("Type this text? Say yes or no."):
        return "Cancelled by the user."
    old = pyperclip.paste()
    pyperclip.copy(text)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(0.3)
    pyperclip.copy(old)
    _log("type_text", f"Typed {len(text)} chars")
    return "Text typed successfully."


ALL_TOOLS = [
    open_app,
    control_volume,
    search_web,
    youtube_search,
    play_video,
    click_on_screen,
    scroll,
    press_keys,
    remember,
    recall,
    take_screenshot,
    get_system_status,
    lock_screen,
    type_text,
]
