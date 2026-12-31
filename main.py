class ChatBot:
    def __init__(self):
        self.name = "Python Bot"

    def get_reply(self, message):
        message = message.lower()

        if message == "hi":
            return "Hello! How are you?"
        elif message == "how are you":
            return "I am fine! How can I help you?"
        elif message == "your name":
            return "I am Python Bot."
        elif message == "bye":
            return "Goodbye! Have a nice day!"
        else:
            return "Sorry, I don't understand."

bot = ChatBot()

print("Welcome to Python ChatBot!")
print("Type 'bye' to exit.")

while True:
    user_message = input("You: ")

    reply = bot.get_reply(user_message)
    print("Bot:", reply)

    if user_message.lower() == "bye":
        break