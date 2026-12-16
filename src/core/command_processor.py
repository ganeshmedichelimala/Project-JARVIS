
from datetime import datetime
import re

class CommandProcessor:
    def calculate(self, command):

        match = re.search(r"\d+", command)

        if match:
            number = match.group()
            print("First number:", number)

        operator_match = re.search(r"[+\-*/]", command)

        if operator_match:
            operator = operator_match.group()
            print("Operator:", operator)

        second_match = re.search(r"\d+$", command)

        if second_match:
            second_number = second_match.group()
            print("Second number:", second_number)

            first_number = float(number)
            second_number = float(second_number)

            if operator == "+":
                result = first_number + second_number
                return f"The result is {result:g}"

            elif operator == "-":
                result = first_number - second_number
                return f"The result is {result:g}"

            elif operator == "*":
                result = first_number * second_number
                return f"The result is {result:g}"

            elif operator == "/":
                if second_number == 0:
                    return "Error: Cannot divide by zero."
                else:
                    result = first_number / second_number
                    return f"The result is {result:g}"
            else:
                return "Error: Unsupported operator."
    def process(self, command):

        command = command.lower().strip()

        # Greeting commands
        if "good morning" in command:
            return "Good morning, Ganesh! Hope you have a productive day."

        elif "good afternoon" in command:
            return "Good afternoon, Ganesh! How can I assist you?"

        elif "good evening" in command:
            return "Good evening, Ganesh! What can I do for you?"

        elif any(word in command.split() for word in ["hello", "hi", "hey"]):
            return "Hello Ganesh! How can I help you today?"

        # Part of the day command
        elif "part of the day" in command or "how is the day" in command:
            current_hour = datetime.now().hour

            if 5 <= current_hour < 12:
                return "It is morning, Ganesh! Have a wonderful day."

            elif 12 <= current_hour < 17:
                return "It is afternoon, Ganesh! Hope your day is going well."

            elif 17 <= current_hour < 21:
                return "It is evening, Ganesh! Hope you had a productive day."

            else:
                return "It is night, Ganesh! Hope you are having a peaceful evening."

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
            return "I am JARVIS, Ganesh's personal AI assistant."

        # Calculator command
        elif command.startswith("calculate"):
            return self.calculate(command)

        # Help command
        elif "help" in command:
            return (
                "Hello Ganesh! I am JARVIS. Here are the commands I understand: "
                "greetings, good morning, good afternoon, good evening, "
                "time, date, calculator, who are you, help, and exit."
            )
        # Owner information commands
        elif "who am i" in command:
            return "You are Ganesh, my creator!"

        elif "what is my name" in command:
            return "Your name is Ganesh."

        elif "who created you" in command:
            return "I was created by Ganesh."
        
        # Exit command
        elif command in ["exit", "quit", "goodbye"]:
            return "Goodbye! Have a great day."

        else:
            return (
        "Sorry, I don't understand that command. "
        "You can ask me for the time, date, or help."
        )
