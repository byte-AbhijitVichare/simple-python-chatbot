import json
import random
import joblib

with open("../data/intents.json") as f:
    data = json.load(f)

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def get_response(text):
    X = vectorizer.transform([text])
    tag = model.predict(X)[0]

    for intent in data["intents"]:
        if intent["tag"] == tag:
            return random.choice(intent["responses"])

    return "I didn't understand."

print("Chatbot is ready. Type 'exit' to stop.")

while True:
    user = input("You: ").lower()
    if user == "exit":
        break
    print("Bot:", get_response(user))
