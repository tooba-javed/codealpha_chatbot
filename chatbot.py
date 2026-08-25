


def get_response(user_input):
    """Return a predefined reply based on simple keyword matching."""
    text = user_input.lower().strip()

    if text in ("hello", "hi", "hey"):
        return "Hi there! How can I help you today?"

    elif "how are you" in text:
        return "I am fine, thank you! How about you?"

    elif "your name" in text:
        return "I'm a simple rule-based chatbot created in Python."

    elif "help" in text:
        return "Sure! You can ask me things like 'hello', 'how are you', or say 'bye' to exit."

    elif "thank" in text:
        return "You're welcome!"

    elif text in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye! Have a great day."

    else:
        return "Sorry, I didn't understand that. Can you rephrase?"


def chat():
    """Main loop that keeps the conversation going until user says bye."""
    print("Chatbot: Hi! I'm your assistant. Type 'bye' to end the chat.\n")

    while True:
        user_input = input("You: ")

        response = get_response(user_input)
        print("Chatbot:", response)

        if user_input.lower().strip() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    chat()