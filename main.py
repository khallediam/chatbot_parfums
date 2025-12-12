from chatbot import PerfumeChatbot

# Your API key
API_KEY = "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"

# Initialize chatbot
bot = PerfumeChatbot("datasetparfum.csv", API_KEY)

# Interactive chat
print("\n" + "="*50)
print("PERFUME CHATBOT - Ask about perfumes!")
print("="*50)
print("Type in English, French, or Arabic")
print("Type 'exit' to quit\n")

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() in ['exit', 'quit', 'bye']:
        print("Goodbye!")
        break

    if user_input:
        response = bot.process(user_input)
        print(f"\nBot: {response}")