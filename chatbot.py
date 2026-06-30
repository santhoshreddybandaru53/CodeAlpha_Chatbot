def get_response(user_input):
    user_input = user_input.lower().strip()

    if user_input in ["hello", "hi", "hey", "good morning", "good evening"]:
        return "Hi there! How can I help you today?"
    elif user_input in ["how are you", "how are you?", "how r u"]:
        return "I am doing great, thanks for asking! How about you?"
    elif user_input in ["i'm fine", "i am fine", "good", "doing well"]:
        return "That is wonderful to hear! Is there anything I can help you with?"
    elif user_input in ["what is your name", "what's your name", "who are you"]:
        return "I am CodeBot, your virtual assistant created for CodeAlpha!"
    elif user_input in ["help", "what can you do"]:
        return "Try saying: hello, how are you, tell me a joke, what is python, or bye."
    elif user_input in ["tell me a joke", "joke"]:
        return "Why do programmers prefer dark mode? Because light attracts bugs!"
    elif user_input in ["what is python", "tell me about python"]:
        return "Python is a popular programming language used in web development, data science, and AI."
    elif user_input in ["thank you", "thanks"]:
        return "You are welcome! Always happy to help."
    elif user_input in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a great day."
    elif user_input == "":
        return "Please type something so I can respond!"
    else:
        return "I am not sure how to respond to that. Type 'help' to see what I can do."

def chatbot():
    print("Welcome to CodeBot - A Simple Rule-Based Chatbot")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("CodeBot:", response, "\n")

        if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            break

chatbot()
