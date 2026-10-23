import subprocess


def adb(command: str) -> str:
    try:
        result = subprocess.run(
            ["adb", *command.split()],
            capture_output=True,
            text=True,
            timeout=20,
        )
        output = result.stdout.strip() or result.stderr.strip() or "No output"
        return output[:4000]
    except FileNotFoundError:
        return "ADB is not installed or not in PATH."
    except Exception as exc:
        return f"ADB command failed: {exc}"


def list_devices() -> str:
    return adb("devices")


def open_android_app(package_name: str) -> str:
    return adb(f"shell am start {package_name}")


def send_android_text(text: str) -> str:
    return adb(f"shell input text '{text}'")


def take_android_screenshot(path: str = "/sdcard/jarvis_screen.png") -> str:
    return adb(f"exec-out screencap -p > {path}")
