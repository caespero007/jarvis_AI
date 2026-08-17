import subprocess
import os

from core.speaker import Speaker

speaker = Speaker()


def launch(app):

    app = app.lower()

    try:

        if app == "chrome":
            subprocess.Popen(
                r"C:\Program Files\Google\Chrome\Application\chrome.exe"
            )

        elif app == "notepad":
            subprocess.Popen("notepad.exe")

        elif app == "calculator":
            subprocess.Popen("calc.exe")

        elif app == "paint":
            subprocess.Popen("mspaint.exe")

        elif app == "explorer":
            subprocess.Popen("explorer.exe")

        else:
            speaker.speak("I don't know that application yet.")
            return

        speaker.speak(f"Opening {app}")

    except Exception as e:

        print(e)

        speaker.speak("Something went wrong.")