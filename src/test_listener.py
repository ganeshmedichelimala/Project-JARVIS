
from src.voice.listen import JarvisListener

listener = JarvisListener()

print("JARVIS: Voice command test started.")

command = listener.listen()

print("Recognized command:", command)
