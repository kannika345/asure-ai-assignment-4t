def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm doing great, thanks for asking!"
    elif "your name" in user_input:
        return "I'm your AI chatbot assistant."
    elif "time" in user_input:
        import datetime
        return f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}."
    elif "date" in user_input:
        import datetime
        return f"Today's date is {datetime.datetime.now().strftime('%Y-%m-%d')}."
    elif "weather" in user_input:
        return "I can't fetch live weather here, but you can check a weather app!"
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand that. Try asking about time, date, or greetings."

print("--- CHATBOT DEMO STARTED ---")
while True:
    user = input("You: ")
    if user.lower() in ["exit", "bye"]:
        print("Chatbot: Goodbye!")
        break
    print("Chatbot:", chatbot_response(user))

