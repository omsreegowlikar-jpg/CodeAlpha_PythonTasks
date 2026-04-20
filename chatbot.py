messages = ["hello", "how are you", "bye"]

print("Simple Chatbot")

for user in messages:
    print("You:", user)

    if user == "hello":
        print("Bot: Hi!")
    elif user == "how are you":
        print("Bot: I'm fine, thanks!")
    elif user == "bye":
        print("Bot: Goodbye!")