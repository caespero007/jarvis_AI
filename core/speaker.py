import pyttsx3

from config import VOICE_RATE, VOICE_VOLUME, VOICE_INDEX
from core.logger import log


class Speaker:

    def __init__(self):

        self.engine = pyttsx3.init()

        self.engine.setProperty("rate", VOICE_RATE)
        self.engine.setProperty("volume", VOICE_VOLUME)

        voices = self.engine.getProperty("voices")

        if voices and VOICE_INDEX < len(voices):
            self.engine.setProperty("voice", voices[VOICE_INDEX].id)

    def speak(self, text: str):

        log(f"Jarvis: {text}")

        self.engine.say(text)
        self.engine.runAndWait()