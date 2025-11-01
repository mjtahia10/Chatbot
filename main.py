from colorama import Fore, Style, init
import random
import time

init(autoreset=True)

study_tips = [
    "Test yourself often instead of just re-reading notes.",
    "Use spaced repetition to review material gradually.",
    "Start with your hardest subject while you are freshest.",
    "Reward yourself after completing a study goal.",
    "Summarize what you learn in your own words.",
    "Stay hydrated; drink water regularly while studying.",
    "Color-code your notes for better organization.",
    "Join a study group to discuss difficult concepts.",
    "Turn off all phone notifications during focus time.",
    "Create mind maps to visually link concepts together."
]

motivational_quotes = [
    "The way to get started is to quit talking and begin doing."
    "Believe you can and you're halfway there."
    "Success is the sum of small efforts, repeated daily."
    "The future belongs to those who believe in the beauty of their dreams."
    "Don't watch the clock; do what it does. Keep going."
    "Our greatest weakness lies in giving up. The most certain way to succeed is always to try just one more time."
    "It does not matter how slowly you go as long as you do not stop."
    "Dream big and dare to fail."
    "The only way to do great work is to love what you do."
    "You are capable of more than you know."
]

subject_help = {
    "Math": "Focus on practice problems. Consistency in solving problems is more important than reading theory."
    "Physics": "Use diagrams and visual models to understand concepts like forces and motion."
    "Chemistry": "Master the Periodic Table and the basics of chemical bonding—they are the building blocks of the subject."
    "Biology": "Draw and label systems like the heart or the cell. Visual memorization works best for anatomy and processes."
    "English": "Always read with a pencil in hand to annotate, mark key themes, and track character development."
    "History": "Don't just memorize dates. Focus on cause-and-effect and the larger context of events. Create timelines."
    "Economics": "Use real-world examples to understand abstract concepts like supply and demand or inflation."
    "Computer Science":"Write and debug code frequently. Theory is important, but practical coding is essential."
    "Philosophy": "Debate the concepts with a study partner. Understanding the arguments (pros and cons) is crucial."
}

def display_menu():
    print(Fore.CYAN + "\n===== Student Helper Menu =====")
    print(Fore.YELLOW + "1. Get Study Tips")
    print("2. Get Motivational Quote")
    print("3. Subject Help")
    print("4. Create Study Routine")
    print("5. Chat Freely")
    print("6. Exit")
    pritn(Fore.CYAN + "==========================\n")
    
def generate_study_routine():
    routine = {
        "Morning": "Quickly review yesterday's most difficult material to activate memory.",
        "Afternoon": "Engage in active recall, such as testing yourself with flashcards or self-quizzing.",
        "Evening": "Work through new assignments or complex readings without distraction.",
        "Night": "Ensure you get 8+ hours of sleep for memory consolidation and focus tomorrow."
    }
    print(Fore.GREEN + "\nRecommended Study Routine: ")
    for k, v in routine.items():
        print(Fore.GREEN + f"{k}: {v}")
    print()
    
def chat_freely():
    print(Fore.CYAN + "\nBot: You Can Chat With Me. Type 'back' to return the menu.\n")
    while True:
        query = input(Fore.YELLOW + "You: ")
        lower().strip()
        if query == "back":
            break
        elif "study" in query:
            print(Fore.GREEN + "Bot: The Key Is Consistency.Try to study at the same time daily. ")
        elif motivation in query:
            print(Fore.MAGENTA + "Bot:" + random.choice(motivational_quotes))
        elif any(sub in query for sub in )
    