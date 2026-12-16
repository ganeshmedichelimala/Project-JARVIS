
from datetime import datetime


class CommandProcessor:

    def process(self, command):

        command = command.lower().strip()

        # Greeting commands
        if any(word in command.split() for word in ["hello", "hi", "hey"]):
            return "Hello! How can I help you?"

        # Time commands
        elif "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}"

        # Date commands
        elif "date" in command or "today" in command:
            current_date = datetime.now().strftime("%d %B %Y")
            return f"Today's date is {current_date}"

        # Identity commands
        elif "who are you" in command:
            return "I am your personal AI assistant."

        # Help command
        elif "help" in command:
            return "You can ask me for the time, date, or help."

        # Exit command
        elif command in ["exit", "quit", "goodbye"]:
            return "Goodbye! Have a great day."

        else:
            return (
        "Sorry, I don't understand that command. "
        "You can ask me for the time, date, or help."
        )
