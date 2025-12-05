import streamlit as st
import joblib
import json
import random

model = joblib.load("../ml_based/model.pkl")
vectorizer = joblib.load("../ml_based/vectorizer.pkl")

with open("../data/intents.json") as f:
    data = json.load(f)

def reply(text):
    X = vectorizer.transform([text])
    tag = model.predict(X)[0]

    for i in data["intents"]:
        if i["tag"] == tag:
            return random.choice(i["responses"])
    return "I didn't understand."

st.title("Simple Chatbot")

msg = st.text_input("You:")

if msg:
    st.write("Bot:", reply(msg))
