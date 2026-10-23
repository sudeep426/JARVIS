import os
import subprocess
import sys
import pyautogui
import pyperclip

SAFE_COMMANDS = {"ls", "pwd", "whoami", "hostname", "dir", "tasklist", "ipconfig", "ifconfig", "systeminfo"}


def open_app(app_name: str) -> str:
    try:
        if sys.platform.startswith("win"):
            os.startfile(app_name)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", app_name])
        else:
            subprocess.Popen([app_name])
        return f"Opened app: {app_name}"
    except Exception as exc:
        return f"Failed to open app: {exc}"


def run_safe_command(command: str) -> str:
    cmd = command.strip()
    if not cmd:
        return "No command provided."

    first_word = cmd.split()[0].lower()
    if first_word not in SAFE_COMMANDS:
        return "Command denied. Only read-only commands are allowed."

    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=15,
        )
        output = result.stdout.strip() or result.stderr.strip() or "No output"
        return output[:4000]
    except Exception as exc:
        return f"Command failed: {exc}"


def take_screenshot(path: str = "screenshot.png") -> str:
    try:
        pyautogui.screenshot(path)
        return f"Screenshot saved to: {path}"
    except Exception as exc:
        return f"Screenshot failed: {exc}"


def copy_to_clipboard(text: str) -> str:
    try:
        pyperclip.copy(text)
        return "Copied to clipboard."
    except Exception as exc:
        return f"Clipboard failed: {exc}"


def read_clipboard() -> str:
    try:
        return pyperclip.paste()
    except Exception as exc:
        return f"Clipboard read failed: {exc}"


def open_browser(url: str) -> str:
    try:
        if sys.platform.startswith("win"):
            os.startfile(url)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", url])
        else:
            subprocess.Popen(["xdg-open", url])
        return f"Opened browser for: {url}"
    except Exception as exc:
        return f"Browser open failed: {exc}"
