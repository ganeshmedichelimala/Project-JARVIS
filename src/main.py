
from src.voice.speech import JarvisVoice
from src.voice.listen import JarvisListener
from src.core.command_processor import CommandProcessor
from src.voice.speech import JarvisVoice


# Display welcome message
def welcome():
    print("=" * 40)
    print("       JARVIS AI ASSISTANT")
    print("=" * 40)
    print("Hello! I am JARVIS.")
    print("Choose your input mode:")
    print("1. Voice mode")
    print("2. Text mode")
    print("=" * 40)


# Main program
def main():

    jarvis = JarvisVoice()
    processor = CommandProcessor()

    welcome()
    jarvis.speak("Hello! I am JARVIS. How may I assist you?")

    mode = input("Select mode (1 or 2): ").strip()

    listener = None

    if mode == "1":
        listener = JarvisListener()
        jarvis.speak("Voice mode activated.")

    elif mode == "2":
        jarvis.speak("Text mode activated.")

    else:
        print("Invalid selection. Please restart JARVIS.")
        return

    # Main command loop
    while True:

        if mode == "1":
            command = listener.listen()

        else:
            command = input("\nYou: ")

        command = command.lower().strip()

        if command == "":
            continue

        response = processor.process(command)

        jarvis.speak(response)

        if command in ["exit", "quit", "goodbye"]:
            break


# Program starting point
if __name__ == "__main__":
    main()
