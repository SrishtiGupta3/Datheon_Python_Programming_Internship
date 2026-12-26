import json
import re

# exit commands
exit_commands = ["bye", "exit", "quit"]

# FAQ data
with open("sample_faq.json", "r") as file:
    data = json.load(file)

# intent rules
rules = {
    "hours": {
        "patterns": [
            r"\b(hours|timings|operating hours|opening hours|business hours)\b",
            r"\b(when|what time)\b.*\b(open|close|operate|operating)\b",
            r"\b(open|close|operate|operating)\b.*\b(when|what time)\b"
        ],
        "answer": data["faqs"][0]["answer"]
    },

    "project_submission": {
        "patterns": [
            r"\b(submit|submitting|submission)\b.*\b(project|internship)\b",
            r"\b(project|internship)\b.*\b(submit|submitting|submission)\b"
        ],
        "answer": data["faqs"][1]["answer"]
    },

    "certificate": {
        "patterns": [
            r"\b(certificate|certification)\b",
            r"\b(get|receive|getting|when)\b.*\b(certificate|certification)\b"
        ],
        "answer": data["faqs"][2]["answer"]
    },

    "thanks": {
        "patterns": [
            r"\b(thanks|thank you|thankyou|thnks|thnku)\b"
        ],
        "answer": "Happy to help!"
    }
}

# CHATBOT
print("=" * 80)
print(" " * 25 + "CUSTOMER SUPPORT CHATBOT")
print("=" * 80)
print()
print("Bot: Hello! How can I help you?")
print()

while True:
    query = input("You: ")

    # Normalizing input
    query = query.strip().lower()
    if not query:
        print("Bot: Please enter a query.")
        continue

    if query in exit_commands:
        print("Bot: Bye! Hope you have a wonderful day!")
        break

    matched = False

    greeting_pattern = r"\b(hello|hi|hey|hii|hiii|good morning|good afternoon)\b"
    if re.search(greeting_pattern, query):
        matched = True
        print("Bot: Hello! How can I help you?")


    for intent, rule in rules.items():
        for pattern in rule["patterns"]:
            if re.search(pattern, query):
                matched = True
                print("Bot:", rule["answer"])
                break
    # fallback
    if not matched:
        print("Bot: Sorry, I don't understand your query.")
        print("Bot: I can help with business hours,")
        print("Bot: project submission, certificates, and related FAQs.")