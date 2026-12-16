
from src.core.command_processor import CommandProcessor

processor = CommandProcessor()

test_commands = [
    "hello",
    "HI",
    "hey there",
    "what time is it",
    "tell me the time",
    "what is today's date",
    "who are you",
    "help",
    "open something",
    "good morning",
    "good afternoon",
    "good evening",
    "who am I",
    "what is my name",
    "who created you",
    "what part of the day is it",
    "how is the day",
    "calculate 10 + 20",
    "calculate 50 - 15",
    "calculate 5 * 6",
    "calculate 100 / 4",
    "calculate 10 / 0",
]

for command in test_commands:

    response = processor.process(command)

    print("You:", command)
    print("JARVIS:", response)
    print("-" * 40)
