from pathlib import Path

import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel

MIC_DEVICE = 1
SAMPLE_RATE = 16000
DURATION = 5

# Load the Whisper model only once when the program starts
print("Loading Whisper model... (first run may take a minute)")
model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)


def listen():

    Path("data").mkdir(exist_ok=True)

    print("\n🎤 Listening...")

    recording = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
        device=MIC_DEVICE
    )

    sd.wait()

    audio_file = "data/recording.wav"

    write(audio_file, SAMPLE_RATE, recording)

    print("Recognizing speech...")

    segments, info = model.transcribe(
        audio_file,
        language="en",
        beam_size=5
    )

    text = ""

    for segment in segments:
        text += segment.text

    text = text.strip().lower()

    print("You:", text)

    return text