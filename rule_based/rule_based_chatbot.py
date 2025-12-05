
def get_response(user_input):
    user_input = user_input.lower().strip()

    exact_responses = {
        "hello": "Hello! How can I help you?",
        "hi": "Hi! What can I do for you?",
        "hey": "Hey! How may I assist?",
        "bye": "Goodbye!",
        "goodbye": "Goodbye!",
        "exit": "Goodbye!",
        "what is your name": "I am a simple Python chatbot.",
        "who are you": "I am a small chatbot made in Python."
    }

    if user_input in exact_responses:
        return exact_responses[user_input]

    if "thank" in user_input:
        return "You're welcome!"

    if "help" in user_input:
        return "Sure! Tell me what you need help with."

    if "how are you" in user_input:
        return "I'm doing well! Thanks for asking."

    return "I didn't understand that. Try asking something else."


print("Chatbot: Hello! Type 'bye' or 'exit' to stop.")

while True:
    user = input("You: ").lower().strip()

    if user in ["bye", "exit", "goodbye"]:
        print("Chatbot: Goodbye!")
        break

    response = get_response(user)
    print("Chatbot:", response)
