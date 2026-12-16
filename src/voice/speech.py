import subprocess


class JarvisVoice:

    def __init__(self):
        self.model = "data/voices/en_US-lessac-medium.onnx"

    def speak(self, text):
        print(f"JARVIS: {text}")

        subprocess.run(
            [
                "piper",
                "--model", self.model,
                "--output_file", "/tmp/jarvis_speech.wav"
            ],
            input=text,
            text=True,
            check=True
        )

        subprocess.run(
            ["paplay", "/tmp/jarvis_speech.wav"],
            check=True
        )