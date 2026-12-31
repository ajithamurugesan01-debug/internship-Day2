
import os
import json
import csv
from dotenv import load_dotenv

# Load bot name
load_dotenv()
BOT_NAME = os.getenv("BOT_NAME", "Python ChatBot")


class ChatBot:

    def __init__(self):
        self.messages = []
        self.replies = {
            "hi": "Hello! How are you?",
            "hello": "Hi! Welcome.",
            "how are you": "I am fine!",
            "your name": f"My name is {BOT_NAME}.",
            "python": "Python is a popular programming language.",
            "what is python": "Python is easy to learn.",
            "thank you": "You're welcome!",
            "bye": "Goodbye! Have a nice day!"
        }
        self.load_history()

    def add_message(self, role, content):
        self.messages.append({
            "role": role,
            "content": content
        })
        self.save_history()

    def get_reply(self, message):
        message = message.lower().strip()

        for keyword, reply in self.replies.items():
            if keyword in message:
                return reply

        return "Sorry, I don't understand."

    def save_history(self):
        with open("chat_history.json", "w") as file:
            json.dump(self.messages, file, indent=4)

    def load_history(self):
        try:
            with open("chat_history.json", "r") as file:
                self.messages = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            self.messages = []


# Student marks report
def student_marks():
    marks = []

    try:
        with open("students.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                marks.append(float(row["marks"]))

        if marks:
            print("\n--- Student Marks Report ---")
            print("Average Marks:", round(sum(marks) / len(marks), 2))
            print("Highest Marks:", max(marks))
            print("Lowest Marks:", min(marks))

    except (FileNotFoundError, KeyError, ValueError):
        print("Please check students.csv file.")


# Run ChatBot
bot = ChatBot()

print("\nWelcome to", BOT_NAME)
print("Type 'bye' to exit.")

while True:
    user = input("\nYou: ")

    bot.add_message("user", user)

    reply = bot.get_reply(user)
    print("Bot:", reply)

    bot.add_message("assistant", reply)

    if user.lower().strip() == "bye":
        break

student_marks()
