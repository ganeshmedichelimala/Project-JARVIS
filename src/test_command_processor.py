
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
    "open something"
]

for command in test_commands:

    response = processor.process(command)

    print("You:", command)
    print("JARVIS:", response)
    print("-" * 40)
