from datetime import datetime
from pathlib import Path

from config import LOG_FILE

# Create logs folder if it doesn't exist
Path("logs").mkdir(exist_ok=True)


def log(message: str):
    """
    Writes a message to the console
    and also saves it to logs/jarvis.log
    """

    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    log_message = f"[{current_time}] {message}"

    print(log_message)

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(log_message + "\n")