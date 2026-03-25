import subprocess


def notify(title: str, message: str) -> None:
    # backslashes and double quotes for AppleScript to understand
    safe_title = title.replace("\\", "\\\\").replace('"', '\\"')
    safe_message = message.replace("\\", "\\\\").replace('"', '\\"')
    subprocess.run([
        "osascript", "-e",
        f'display notification "{safe_message}" with title "{safe_title}" sound name "Glass"'
    ])
