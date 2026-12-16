
import sounddevice as sd
import vosk
import json


class JarvisListener:

    def __init__(self):
        self.model = vosk.Model(
            "data/models/vosk-model-small-en-us-0.15"
        )

        self.recognizer = vosk.KaldiRecognizer(
            self.model, 16000
        )

    def listen(self):

        print("JARVIS: Listening...")

        with sd.RawInputStream(
            samplerate=16000,
            blocksize=8000,
            dtype="int16",
            channels=1
        ) as stream:

            while True:
                data, overflowed = stream.read(4000)

                if self.recognizer.AcceptWaveform(bytes(data)):
                    result = json.loads(
                        self.recognizer.Result()
                    )

                    command = result.get("text", "")

                    if command:
                        print("You:", command)
                        return command
