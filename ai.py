import nltk
from nltk.chat.util import Chat, reflections

# Download necessary NLTK data (only needs to be done once)
nltk.download('punkt')

# Define chatbot patterns and responses
pairs = [
    [
        r"hi|hello|hey",
        ["Hello!", "Hi there!", "Hey! How can I help you?"]
    ],
    [
        r"what is your name ?",
        ["I am a chatbot created by CodTech!",]
    ],
    [
        r"how are you ?",
        ["I'm doing great, thank you!", "I'm here to help you. What can I do for you?"]
    ],
    [
        r"(.*) your name ?",
        ["My name is CodBot, your virtual assistant."]
    ],
    [
        r"what do you do ?",
        ["I answer questions and help you understand things using NLP."]
    ],
    [
        r"(.*) (location|city) ?",
        ['I am located on the internet, everywhere and nowhere at once!']
    ],
    [
        r"how can NLP help me ?",
        ["NLP helps machines understand human language to make interaction easier."]
    ],
    [
        r"quit",
        ["Bye! It was nice talking to you. Have a great day!"]
    ],
    [
        r"(.*)",
        ["I am not sure I understand. Can you please rephrase that?"]
    ]
]

# Create chatbot
chatbot = Chat(pairs, reflections)

# Start chat
def start_chat():
    print("Hello! I'm CodBot. Type 'quit' to exit.")
    chatbot.converse()

# Run chatbot
if __name__ == "__main__":
    start_chat()