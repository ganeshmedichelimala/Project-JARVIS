
import sounddevice as sd
import vosk
import json

MODEL_PATH = "data/models/vosk-model-small-en-us-0.15"

model = vosk.Model(MODEL_PATH)

recognizer = vosk.KaldiRecognizer(model, 16000)

print("JARVIS: Speech recognition test started.")
print("Speak something. Press Ctrl+C to stop.")

def audio_callback(indata, frames, time, status):
    if status:
        print(status)

    if recognizer.AcceptWaveform(bytes(indata)):
        result = json.loads(recognizer.Result())
        text = result.get("text", "")

        if text:
            print("You said:", text)


try:
    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=audio_callback
    ):
        while True:
            sd.sleep(1000)

except KeyboardInterrupt:
    print("\nJARVIS: Speech recognition test stopped.")
