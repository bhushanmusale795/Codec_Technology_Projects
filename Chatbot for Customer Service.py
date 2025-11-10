import re

# Define the chatbot's responses
responses = {
    "hello": "Hi! How can I assist you today?",
    "how are you": "I'm doing well, thank you for asking!",
    "order status": "Please provide your order number, and I can help you track it.",
    "refund": "To request a refund, please visit our refund page or contact support.",
    "goodbye": "Goodbye! Have a great day!"
}

# Function to clean and match user input
def chatbot_response(user_input):
    user_input = user_input.lower()  # Convert to lowercase for consistency
    for pattern, response in responses.items():
        if re.search(pattern, user_input):
            return response
    return "Sorry, I didn't understand that. Could you please rephrase?"

# Main loop to interact with the chatbot
def main():
    print("Welcome to the customer service chatbot!")
    print("You can ask about order status, refunds, or just chat. Type 'exit' to end the conversation.")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        response = chatbot_response(user_input)
        print(f"Bot: {response}")

if __name__ == "__main__":
    main()
