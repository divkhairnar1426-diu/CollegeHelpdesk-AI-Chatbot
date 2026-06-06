import random

# Predefined responses
responses = {
    "admission": [
        "Admissions are open from June to August.",
        "You can apply online through the college portal.",
        "Required documents include mark sheets, ID proof, and passport-size photos."
    ],

    "exam": [
        "The exam timetable will be available on the college website.",
        "Semester exams are conducted twice a year.",
        "Please contact the examination department for detailed schedules."
    ],

    "fees": [
        "Fee payment can be done online or at the accounts office.",
        "The fee structure is available on the college website.",
        "Scholarships are available for eligible students."
    ],

    "library": [
        "The library is open from 8 AM to 8 PM.",
        "Students can borrow up to 5 books at a time.",
        "Digital library access is available using your student ID."
    ],

    "hostel": [
        "Hostel facilities are available for both boys and girls.",
        "Hostel admission forms can be collected from the administration office.",
        "Wi-Fi and mess facilities are available in the hostel."
    ],

    "campus": [
        "The campus includes sports facilities, a cafeteria, and a library.",
        "Free Wi-Fi is available throughout the campus.",
        "Medical assistance is available at the campus health center."
    ]
}

# Intent keywords
intents = {
    "admission": ["admission", "apply", "enroll", "registration"],
    "exam": ["exam", "test", "schedule", "timetable"],
    "fees": ["fee", "fees", "payment", "scholarship"],
    "library": ["library", "book", "books"],
    "hostel": ["hostel", "room", "accommodation"],
    "campus": ["campus", "wifi", "canteen", "sports", "facility"]
}

def detect_intent(user_input):
    user_input = user_input.lower()

    for intent, keywords in intents.items():
        for keyword in keywords:
            if keyword in user_input:
                return intent

    return None

def chatbot():
    print("🤖 College Helpdesk Chatbot")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Bot: Thank you! Have a great day.")
            break

        intent = detect_intent(user_input)

        if intent:
            print("Bot:", random.choice(responses[intent]))
        else:
            print("Bot: Sorry, I couldn't understand your query. Please ask about admissions, exams, fees, library, hostel, or campus facilities.")

if __name__ == "__main__":
    chatbot()
