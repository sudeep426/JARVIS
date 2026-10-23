from app.tools.pc_tools import (
    open_app,
    run_safe_command,
    take_screenshot,
    copy_to_clipboard,
    open_browser,
)
from app.tools.mobile_tools import list_devices, open_android_app
from openai import OpenAI
from app.config import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You are JARVIS, a helpful AI assistant.
You can interact with the user's PC and Android device.
Always ask for confirmation before risky actions.
Keep responses concise and useful.
"""


def handle_message(message: str) -> str:
    if not OPENAI_API_KEY:
        return "No OPENAI_API_KEY configured."

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": message},
        ],
        temperature=0.4,
    )
    return response.choices[0].message.content


def route_command(message: str) -> str:
    lower = message.lower()

    if "notepad" in lower and "open" in lower:
        return open_app("notepad")

    if "browser" in lower and "open" in lower:
        return open_browser("https://www.google.com")

    if "screenshot" in lower:
        return take_screenshot()

    if "copy" in lower and "clipboard" in lower:
        return copy_to_clipboard("JARVIS activated")

    if "device" in lower and "android" in lower:
        return list_devices()

    if "whatsapp" in lower and "open" in lower:
        return open_android_app("com.whatsapp")

    if "ls" in lower or "dir" in lower or "pwd" in lower:
        if "ls" in lower:
            return run_safe_command("ls")
        if "dir" in lower:
            return run_safe_command("dir")
        return run_safe_command("pwd")

    return handle_message(message)
