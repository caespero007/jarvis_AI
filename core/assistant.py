from core.speaker import Speaker
from core.parser import execute


class Assistant:

    def __init__(self):

        self.speaker = Speaker()

    def process(self, command):

        command = command.lower().strip()

        if command == "":
            return

        if "exit" in command:

            self.speaker.speak("Goodbye MASTER.")

            raise SystemExit

        elif "hi jarvis" in command:

            self.speaker.speak(
                "Hello MASTER. How can I help you?"
            )

        else:

            success = execute(command)

            if not success:

                self.speaker.speak(
                    "Sorry, I don't know that command yet."
                )