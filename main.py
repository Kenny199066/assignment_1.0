import random
import time


# -----------------------------
# QUIZ QUESTIONS DATABASE
# -----------------------------

quiz_questions = {
    "math": [
        {
            "question": "What is 5 + 7?",
            "choices": {
                "A": "10",
                "B": "11",
                "C": "12",
                "D": "13"
            },
            "answer": "C"
        },
        {
            "question": "What is 9 x 3?",
            "choices": {
                "A": "27",
                "B": "21",
                "C": "18",
                "D": "30"
            },
            "answer": "A"
        },
        {
            "question": "What is 100 divided by 4?",
            "choices": {
                "A": "20",
                "B": "25",
                "C": "40",
                "D": "50"
            },
            "answer": "B"
        },
        {
            "question": "What is the square root of 64?",
            "choices": {
                "A": "6",
                "B": "7",
                "C": "8",
                "D": "9"
            },
            "answer": "C"
        }
    ],

    "general knowledge": [
        {
            "question": "What is the capital city of Kenya?",
            "choices": {
                "A": "Mombasa",
                "B": "Nairobi",
                "C": "Kisumu",
                "D": "Nakuru"
            },
            "answer": "B"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "choices": {
                "A": "Earth",
                "B": "Venus",
                "C": "Mars",
                "D": "Jupiter"
            },
            "answer": "C"
        },
        {
            "question": "How many days are there in a leap year?",
            "choices": {
                "A": "365",
                "B": "366",
                "C": "364",
                "D": "360"
            },
            "answer": "B"
        },
        {
            "question": "Which gas do humans breathe in to survive?",
            "choices": {
                "A": "Oxygen",
                "B": "Carbon dioxide",
                "C": "Nitrogen",
                "D": "Hydrogen"
            },
            "answer": "A"
        }
    ],

    "history": [
        {
            "question": "Who was the first President of Kenya?",
            "choices": {
                "A": "Daniel Moi",
                "B": "Mwai Kibaki",
                "C": "Jomo Kenyatta",
                "D": "Uhuru Kenyatta"
            },
            "answer": "C"
        },
        {
            "question": "In which year did Kenya gain independence?",
            "choices": {
                "A": "1960",
                "B": "1963",
                "C": "1964",
                "D": "1970"
            },
            "answer": "B"
        },
        {
            "question": "The Great Wall is found in which country?",
            "choices": {
                "A": "India",
                "B": "China",
                "C": "Japan",
                "D": "Egypt"
            },
            "answer": "B"
        },
        {
            "question": "Who was the first President of the United States?",
            "choices": {
                "A": "Abraham Lincoln",
                "B": "George Washington",
                "C": "Thomas Jefferson",
                "D": "John Adams"
            },
            "answer": "B"
        }
    ]
}


# -----------------------------
# FUNCTION TO DISPLAY CATEGORIES
# -----------------------------

def display_categories():
    print("\nAvailable Quiz Categories:")
    print("1. Math")
    print("2. General Knowledge")
    print("3. History")


# -----------------------------
# FUNCTION TO GET USER CATEGORY
# -----------------------------

def choose_category():
    while True:
        try:
            display_categories()
            choice = input("\nChoose a category by entering 1, 2, or 3: ")

            if choice == "1":
                return "math"
            elif choice == "2":
                return "general knowledge"
            elif choice == "3":
                return "history"
            else:
                raise ValueError("Invalid category selected.")

        except ValueError as error:
            print(f"Error: {error}")
            print("Please choose only 1, 2, or 3.")


# -----------------------------
# FUNCTION TO ASK ONE QUESTION
# -----------------------------

def ask_question(question_data, question_number, time_limit):
    print(f"\nQuestion {question_number}:")
    print(question_data["question"])

    for option, choice in question_data["choices"].items():
        print(f"{option}. {choice}")

    start_time = time.time()

    try:
        user_answer = input("Enter your answer A, B, C, or D: ").upper()

        end_time = time.time()
        time_taken = end_time - start_time

        if time_taken > time_limit:
            print("Time is up!")
            print(f"The correct answer was {question_data['answer']}.")
            return 0

        if user_answer not in ["A", "B", "C", "D"]:
            raise ValueError("Invalid answer. You must enter A, B, C, or D.")

        if user_answer == question_data["answer"]:
            print("Correct!")
            return 1
        else:
            print("Wrong!")
            print(f"The correct answer was {question_data['answer']}.")
            return 0

    except ValueError as error:
        print(f"Error: {error}")
        print(f"The correct answer was {question_data['answer']}.")
        return 0


# -----------------------------
# FUNCTION TO GIVE FEEDBACK
# -----------------------------

def give_feedback(score, total_questions):
    percentage = (score / total_questions) * 100

    print("\n-----------------------------")
    print("QUIZ COMPLETED")
    print("-----------------------------")
    print(f"Your score: {score}/{total_questions}")
    print(f"Percentage: {percentage:.1f}%")

    if percentage >= 80:
        print("Feedback: Excellent!")
    elif percentage >= 50:
        print("Feedback: Good!")
    else:
        print("Feedback: Try Again!")


# -----------------------------
# MAIN QUIZ FUNCTION
# -----------------------------

def run_quiz():
    print("=============================")
    print("WELCOME TO THE QUIZ APP")
    print("=============================")

    category = choose_category()

    questions = quiz_questions[category]

    random.shuffle(questions)

    score = 0
    total_questions = len(questions)
    time_limit = 15

    print(f"\nYou selected: {category.title()}")
    print(f"You have {time_limit} seconds for each question.")

    for index, question in enumerate(questions, start=1):
        points = ask_question(question, index, time_limit)
        score += points

    give_feedback(score, total_questions)


# -----------------------------
# PROGRAM STARTS HERE
# -----------------------------

run_quiz()