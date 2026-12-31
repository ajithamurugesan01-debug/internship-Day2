
class ChatBot:
    def get_reply(self, message):
        message = message.lower()

        if message == "hi":
            return "Hello! How are you?"
        elif message == "hello":
            return "Hi! Welcome."
        elif message == "how are you":
            return "I am fine! How can I help you?"
        elif message == "your name":
            return "I am Python ChatBot."
        elif message == "python":
            return "Python is a popular programming language."
        elif message == "what can you do":
            return "I can answer simple questions."
        elif message == "thank you":
            return "You're welcome!"
        elif message == "bye":
            return "Goodbye! Have a nice day!"
        else:
            return "Sorry, I don't understand."


bot = ChatBot()

print("Welcome to Python ChatBot!")
print("Type 'bye' to exit.")

while True:
    user = input("You: ")
    reply = bot.get_reply(user)
    print("Bot:", reply)

    if user.lower() == "bye":
        break
