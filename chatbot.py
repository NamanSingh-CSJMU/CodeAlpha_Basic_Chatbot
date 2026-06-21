import random
from datetime import datetime

def start_enhanced_chat():
    print("Welcome to the Chatbot fOR CodeAlpha! (Type 'bye' to exit)")
    print("-" * 50)
    
    # 1. Lists of dynamic responses
    greetings = [
        "Hello there!", 
        "Hi! How can I help you today?", 
        "Hey! What's on your mind?"
    ]
    
    how_are_you_replies = [
        "I'm doing great, thanks for asking!", 
        "I'm just a script, but I'm feeling 100% bug-free!", 
        "All systems go! How about you?"
    ]
    
    unknown_replies = [
        "I'm not sure I understand.", 
        "Could you rephrase that?", 
        "I'm still learning! I only know about greetings and the time right now."
    ]
    
    while True:
        try:
            # Get input and convert to lowercase
            user_input = input("You: ").strip().lower()
            
            # 2. Exit condition (checked first)
            # any() checks if any of the words in our list exist in the user's input
            if any(word in user_input for word in ["bye", "goodbye", "exit", "quit"]):
                print("Chatbot: Goodbye! Catch you later!")
                break
                
            # 3. Keyword-based matching instead of exact string matching
            elif any(word in user_input for word in ["hello", "hi", "hey"]):
                # random.choice() picks a random reply from our list
                print(f"Chatbot: {random.choice(greetings)}")
                
            elif "how are you" in user_input:
                print(f"Chatbot: {random.choice(how_are_you_replies)}")
                
            elif "name" in user_input:
                print("Chatbot: I am an enhanced Python chatbot.")
                
            # 4. New Feature: Telling the current time
            elif "time" in user_input:
                # Fetch the current time and format it (e.g., 02:30 PM)
                current_time = datetime.now().strftime("%I:%M %p")
                print(f"Chatbot: The current time is {current_time}.")
                
            # 5. Fallback for unrecognized input
            else:
                print(f"Chatbot: {random.choice(unknown_replies)}")
                
        # 6. Graceful exit if the user presses Ctrl+C
        except KeyboardInterrupt:
            print("\nChatbot: Force quit detected. Goodbye!")
            break

# Run the chatbot
if __name__ == "__main__":
    start_enhanced_chat()