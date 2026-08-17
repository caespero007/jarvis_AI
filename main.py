from core.listener import listen
from core.assistant import Assistant

assistant = Assistant()

print("========== JARVIS ==========")

while True:

    command = listen()

    assistant.process(command)