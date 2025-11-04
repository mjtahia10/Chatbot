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

# **FIX 1: Added commas to separate list items in motivational_quotes**
motivational_quotes = [
    "The way to get started is to quit talking and begin doing.",
    "Believe you can and you're halfway there.",
    "Success is the sum of small efforts, repeated daily.",
    "The future belongs to those who believe in the beauty of their dreams.",
    "Don't watch the clock; do what it does. Keep going.",
    "Our greatest weakness lies in giving up. The most certain way to succeed is always to try just one more time.",
    "It does not matter how slowly you go as long as you do not stop.",
    "Dream big and dare to fail.",
    "The only way to do great work is to love what you do.",
    "You are capable of more than you know."
]

subject_help = {
    'math': Fore.BLUE + "Math is all about consistency! Don't just read the solutions, practice solving problems every day. Master one topic before moving to the next.",
    'science': Fore.BLUE + "Focus on understanding the concepts, not just memorizing. Draw diagrams, make flashcards, and try to explain complex ideas in your own words.",
    'english': Fore.BLUE + "To improve English, read widely and write regularly. Practice grammar rules and learn new vocabulary in context, not in isolation.",
    'history': Fore.BLUE + "Use timelines and maps to visualize events. Connect the causes and consequences to create a story, which makes it easier to remember.",
    'computer': Fore.BLUE + """The key to Computer Science is practice! The more code you write, the more bugs you fix, the better you become. Focus on algorithms and data structures."""
}
    
# **FIX 2: Corrected 'pritn' to 'print' in the function name**
def display_menu():
    print(Fore.CYAN + "\n===== Student Helper Menu =====")
    print(Fore.YELLOW + "1. Get Study Tips")
    print("2. Get Motivational Quote")
    print("3. Subject Help")
    print("4. Create Study Routine")
    print("5. Chat Freely")
    print("6. Exit")
    print(Fore.CYAN + "==========================\n") # Corrected function name
    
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
        # **FIX 3A: Assigned the result of lower().strip() back to 'query'**
        # **FIX 3B: Corrected the call from 'lower().strip()' to 'query.lower().strip()'**
        query = query.lower().strip() 
        if query == "back":
            break
        elif "study" in query:
            print(Fore.GREEN + "Bot: The Key Is Consistency.Try to study at the same time daily. ")
        # **FIX 4 (Logical/Name Error): Corrected 'motivation in query' to 'motivation' in query**
        elif "motivation" in query: 
            print(Fore.MAGENTA + "Bot: " + random.choice(motivational_quotes))
        elif any(sub in query for sub in subject_help):
            for sub in subject_help:
                if sub in query:
                    print(Fore.BLUE + f"Bot: {subject_help[sub]}")
                    break
        elif "thank" in query:
            print(Fore.CYAN + "Bot: You're welcome! Keep working hard.")
        else:
            print(Fore.RED + "Bot: I'm still learning to respond better. Try asking about study, motivation, or subjects.")

def student_helper_bot():
    print(Fore.CYAN + "Student Helper Bot: Hello! I'm your AI study companion.")
    time.sleep(0.5)
    print(Fore.CYAN + "Let's get started!\n")
    
    while True:
        display_menu()
        choice = input(Fore.YELLOW + "Enter your choice (1-6): ").strip()
        
        if choice == "1":
            print(Fore.GREEN + "\nBot: Here's a useful study tip for you —")
            print(Fore.GREEN + random.choice(study_tips))
        elif choice == "2":
            print(Fore.MAGENTA + "\nBot: " + random.choice(motivational_quotes))

        elif choice == "3":
            subject = input(Fore.YELLOW + "\nEnter the subject (Math, Science, English, History, Computer): ").lower().strip()
            if subject in subject_help:
                print(Fore.BLUE + "Bot: " + subject_help[subject])
            else:  
                print(Fore.RED + "Bot: Sorry, I don't have specific advice for that subject yet.")
        elif choice == "4":
            generate_study_routine()
        elif choice == "5":
            chat_freely()
        elif choice == "6":
            print(Fore.CYAN + "\nBot: Goodbye! Keep studying and stay positive.")
            break
        else:
            print(Fore.RED + "Invalid option. Please select from 1-6.")
            
if __name__ == "__main__":
    student_helper_bot()
        