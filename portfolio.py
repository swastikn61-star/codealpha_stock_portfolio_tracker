def get_response(user_input):
    """
    Returns a predefined response based on user input
    """
    # Convert input to lowercase to make matching case-insensitive
    user_input = user_input.lower().strip()
   
    if user_input in ["hi", "hello", "hey", "hola"]:
        return "Hello there! 😊 How can I help you today?"
       
    elif user_input in ["how are you", "how r u", "how are u", "hru"]:
        return "I'm doing great, thank you! 🚀 How about you?"
       
    elif user_input in ["bye", "goodbye", "see you", "byee", "cya"]:
        return "Goodbye! Have a great day! 👋"
       
    elif user_input in ["thanks", "thank you", "ty"]:
        return "You're welcome! 😄"
       
    elif user_input in ["what is your name", "who are you", "your name"]:
        return "I'm Grok Mini – your friendly rule-based chatbot!"
       
    elif user_input in ["what can you do", "help", "what do you do"]:
        return "I can say hello, tell you how I'm feeling, say goodbye... and that's about it for now 😅 What would you like to talk about?"
       
    else:
        return "Sorry, I didn't understand that... 😅 Try saying hi, how are you, or bye!"


def chatbot():
    print("🤖 Chatbot started! Type 'bye' to exit.")
    print("-" * 40)
   
    while True:
        # Get input from user
        message = input("You: ")
       
        # Check if user wants to exit
        if message.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            print("Chatbot: Goodbye! See you next time! 👋")
            break
       
        # Get and print the response
        response = get_response(message)
        print("Chatbot:", response)


# Start the chatbot
if __name__ == "__main__":
    chatbot()

