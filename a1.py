# ------------------------------------------------------
# 1) IMPORTS & SETUP
# ------------------------------------------------------
from colorama import Fore, Style, init
from textblob import TextBlob

# Initialize colorama
init(autoreset=True)

# ------------------------------------------------------
# 2) INITIAL GREETING
# ------------------------------------------------------
print(Fore.CYAN + "👋 Welcome to the AI Sentiment Bot 🕵️")

# ------------------------------------------------------
# 3) USER NAME INPUT
# ------------------------------------------------------
name = input("Enter your name: ").strip()
if name == "":
    name = "Mystery Agent"

print(Fore.CYAN + f"Hello, {name}!\n")

# ------------------------------------------------------
# 4) CONVERSATION HISTORY
# ------------------------------------------------------
history = []   # (text, polarity, sentiment_type)

# ------------------------------------------------------
# 5) INSTRUCTIONS
# ------------------------------------------------------
print("Instructions:")
print("- Type anything to analyze sentiment")
print("- Type 'history' to see conversation history")
print("- Type 'reset' to clear history")
print("- Type 'exit' to quit\n")

# ------------------------------------------------------
# 6) MAIN INTERACTION LOOP
# ------------------------------------------------------
while True:
    user_input = input("You: ").strip()

    if user_input == "":
        print("Please enter some text.")
        continue

    # 6.1) EXIT COMMAND
    if user_input.lower() == "exit":
        print(Fore.CYAN + "👋 Goodbye! Thanks for chatting.")
        break

    # 6.2) RESET COMMAND
    elif user_input.lower() == "reset":
        history.clear()
        print(Fore.YELLOW + "🔄 Conversation history cleared.")
        continue

    # 6.3) HISTORY COMMAND
    elif user_input.lower() == "history":
        if not history:
            print("No conversation history yet.")
        else:
            print("\nConversation History:")
            for text, polarity, sentiment in history:
                print(f"- {text} | {polarity:.2f} | {sentiment}")
        continue

    # 6.4) SENTIMENT ANALYSIS
    blob = TextBlob(user_input)
    polarity = blob.sentiment.polarity

    if polarity > 0.25:
        sentiment = "Positive"
        color = Fore.GREEN
        emoji = "😊"
    elif polarity < -0.25:
        sentiment = "Negative"
        color = Fore.RED
        emoji = "😢"
    else:
        sentiment = "Neutral"
        color = Fore.YELLOW
        emoji = "😐"

    history.append((user_input, polarity, sentiment))

    print(color + f"{emoji} Sentiment: {sentiment}")
    print(color + f"Polarity Score: {polarity:.2f}")

# ------------------------------------------------------
# END
# ------------------------------------------------------
