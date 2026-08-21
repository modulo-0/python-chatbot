import json
import random

# Charger les intents
with open("intents.json", "r", encoding="utf-8") as f:
    data = json.load(f)

def get_response(message):
    message = message.lower().strip()

    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            if pattern in message:
                return random.choice(intent["responses"])

    return "Désolé, je n'ai pas compris. Peux-tu reformuler ?"