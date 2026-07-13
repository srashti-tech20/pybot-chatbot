import datetime


def get_response(user_input):
    # Clean the user input
    user_input = user_input.lower().strip()

    if user_input in ["hi", "hello", "hey", "hii", "heyy"]:
        return "Hello! Nice to meet you."


    elif user_input in ["how are you", "how are you doing", "how's it going", "how's everything"]:
        return "I'm doing great! Thanks for asking."


    elif user_input in ["what is your name", "your name", "who are you"]:
        return "My name is PyBot."


    elif user_input in ["who made you", "who created you", "your creator"]:
        return "I was created using Python."


    elif user_input in ["what can you do", "help", "commands", "features"]:
        return (
            "I can:\n"
            "- Greet you\n"
            "- Tell the current time\n"
            "- Tell today's date\n"
            "- Introduce myself\n"
            "- Tell who created me\n"
            "- Chat a little\n"
            "- Exit when you type bye"
        )


    elif user_input in ["time", "current time", "what is the time", "tell me the time"]:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        return f"The current time is {current_time}"


    elif user_input in ["date", "today's date", "what is today's date", "tell me the date"]:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        return f"Today's date is {current_date}"


    elif user_input in ["thanks", "thank you", "thx", "ty"]:
        return "You're welcome!"


    elif user_input in ["bye", "goodbye", "exit", "quit", "see you"]:
        return "exit"


    else:
        return "Sorry, I don't understand that."


def chatbot():
    print("PyBot: Hi! I'm PyBot. Type 'quit' to exit.")
    print("─" * 40)

    while True:

        user_input = input("You: ")

        response = get_response(user_input)

        if response == "exit":
            print("PyBot: Goodbye! See you next time.")
            break

        print(f"PyBot: {response}")


# entry point
if __name__ == "__main__":
    chatbot()
