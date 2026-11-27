import random

# Optional voice library
try:
    import pyttsx3

    engine = pyttsx3.init()
    engine.setProperty("rate", 165)
    engine.setProperty("volume", 1.0)
    voice_available = True

except Exception:
    engine = None
    voice_available = False


def speak(text):
    """Speak the game announcement."""
    print("\nHOST:", text)

    if voice_available:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception:
            pass


# Question bank divided into 3 levels
levels = {
    "Level 1 - Easy": [
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["A) Earth", "B) Mars", "C) Jupiter", "D) Venus"],
            "answer": "B",
            "prize": 1000
        },
        {
            "question": "What is the capital of India?",
            "options": ["A) Mumbai", "B) Jaipur", "C) New Delhi", "D) Kolkata"],
            "answer": "C",
            "prize": 2000
        },
        {
            "question": "How many days are there in a leap year?",
            "options": ["A) 365", "B) 366", "C) 364", "D) 360"],
            "answer": "B",
            "prize": 3000
        },
        {
            "question": "Which animal is called the King of the Jungle?",
            "options": ["A) Tiger", "B) Elephant", "C) Lion", "D) Bear"],
            "answer": "C",
            "prize": 5000
        },
        {
            "question": "Which is the national bird of India?",
            "options": ["A) Sparrow", "B) Peacock", "C) Parrot", "D) Eagle"],
            "answer": "B",
            "prize": 10000
        }
    ],

    "Level 2 - Medium": [
        {
            "question": "Who wrote the national anthem of India?",
            "options": [
                "A) Rabindranath Tagore",
                "B) Bankim Chandra Chatterjee",
                "C) Sarojini Naidu",
                "D) Mahatma Gandhi"
            ],
            "answer": "A",
            "prize": 20000
        },
        {
            "question": "What is the capital of Uttarakhand?",
            "options": ["A) Dehradun", "B) Nainital", "C) Haridwar", "D) Almora"],
            "answer": "A",
            "prize": 40000
        },
        {
            "question": "Which gas do plants absorb during photosynthesis?",
            "options": ["A) Oxygen", "B) Nitrogen", "C) Carbon dioxide", "D) Hydrogen"],
            "answer": "C",
            "prize": 60000
        },
        {
            "question": "Who was the first President of India?",
            "options": [
                "A) Jawaharlal Nehru",
                "B) Dr. Rajendra Prasad",
                "C) Sardar Patel",
                "D) Dr. APJ Abdul Kalam"
            ],
            "answer": "B",
            "prize": 80000
        },
        {
            "question": "Which is the largest ocean in the world?",
            "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
            "answer": "D",
            "prize": 100000
        }
    ],

    "Level 3 - Hard": [
        {
            "question": "Which is the hardest natural substance?",
            "options": ["A) Gold", "B) Iron", "C) Diamond", "D) Silver"],
            "answer": "C",
            "prize": 200000
        },
        {
            "question": "Who discovered penicillin?",
            "options": ["A) Isaac Newton", "B) Alexander Fleming", "C) Albert Einstein", "D) Louis Pasteur"],
            "answer": "B",
            "prize": 300000
        },
        {
            "question": "Which is the smallest bone in the human body?",
            "options": ["A) Femur", "B) Tibia", "C) Stapes", "D) Radius"],
            "answer": "C",
            "prize": 500000
        },
        {
            "question": "What is the chemical symbol of Tungsten?",
            "options": ["A) T", "B) Tu", "C) Tg", "D) W"],
            "answer": "D",
            "prize": 700000
        },
        {
            "question": "Which scientist developed the theory of relativity?",
            "options": ["A) Galileo", "B) Albert Einstein", "C) Newton", "D) Tesla"],
            "answer": "B",
            "prize": 1000000
        }
    ]
}


def use_50_50(question):
    """Remove two incorrect options."""

    correct = question["answer"]

    wrong_options = [
        option for option in question["options"]
        if option[0] != correct
    ]

    remove_options = random.sample(wrong_options, 2)

    remaining_options = [
        option for option in question["options"]
        if option not in remove_options
    ]

    print("\n50:50 Lifeline activated!")
    print("Two incorrect options removed.")

    return remaining_options


def play_game():

    total_winnings = 0
    lifeline_used = False

    print("\n" + "=" * 45)
    print("       WELCOME TO PYTHON KBC")
    print("=" * 45)

    speak("Welcome to Kaun Banega Crorepati!")
    speak("Let's start your game. Best of luck!")

    for level_name, questions in levels.items():

        print("\n" + "#" * 45)
        print(level_name)
        print("#" * 45)

        speak("Welcome to " + level_name)

        for question in questions:

            print("\n" + "-" * 45)
            print("Current Winnings: Rs.", f"{total_winnings:,}")
            print("Prize:", f"Rs. {question['prize']:,}")
            print("-" * 45)

            print("\n" + question["question"])

            available_options = question["options"].copy()

            if not lifeline_used:
                print("\nType L for 50:50 Lifeline")

            print("Type Q to quit the game")

            while True:

                for option in available_options:
                    print(option)

                user_answer = input(
                    "\nYour answer (A/B/C/D): "
                ).strip().upper()

                if user_answer == "Q":

                    speak("You have decided to quit the game.")
                    speak(f"You take home {total_winnings} rupees.")

                    print("\nFinal winnings:", f"Rs. {total_winnings:,}")
                    return

                if user_answer == "L":

                    if lifeline_used:
                        print("Lifeline already used!")
                        continue

                    available_options = use_50_50(question)
                    lifeline_used = True
                    continue

                valid_answers = [
                    option[0] for option in available_options
                ]

                if user_answer in valid_answers:
                    break

                print("Invalid input! Enter a valid option, L or Q.")

            # Check answer
            if user_answer == question["answer"]:

                total_winnings += question["prize"]

                print("\nCORRECT ANSWER!")
                print(f"You won Rs. {question['prize']:,}!")
                print(f"Total winnings: Rs. {total_winnings:,}")

                speak("Bilkul sahi jawab!")
                speak(f"You have won {question['prize']} rupees!")

            else:

                print("\nWRONG ANSWER!")
                print("Correct answer was:", question["answer"])
                print(f"Your final winnings: Rs. {total_winnings:,}")

                speak("Oh no! That is the wrong answer.")
                speak(f"You leave the game with {total_winnings} rupees.")
                speak("Thank you for playing Kaun Banega Crorepati!")

                return

        # Level completed
        print("\n", level_name, "COMPLETED!")
        speak("Congratulations! You have completed this level.")

    # Game completed
    print("\n" + "=" * 45)
    print("YOU ARE THE WINNER!")
    print("Total Prize: Rs.", f"{total_winnings:,}")
    print("=" * 45)

    speak("Fantastic! You have answered all questions correctly.")
    speak(f"Congratulations! You have won {total_winnings} rupees.")
    speak("You are today's champion! Thank you for playing.")


# Start game
if __name__ == "__main__":
    try:
        play_game()

    except KeyboardInterrupt:
        print("\nGame stopped. Thank you for playing!")
