from script_ai import get_response

print("Chatbot démarré. Tape 'quit' pour quitter.\n")

while True:
    user_input = input("Toi : ")
    if user_input.lower() == "quit":
        print("Bot : Au revoir !")
        break
    response = get_response(user_input)
    print(f"Bot : {response}\n")