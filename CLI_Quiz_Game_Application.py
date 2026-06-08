''' Build an interactive quiz app that runs in the terminal and scores users based on correct answers.'''
###
Create a list of questions each with a question text,multiple choices (A,B,C,D), The correct answer 
 a list of possible answers, and the index of the correct answer. ###

 #A list of questions for the quiz
 question= [
    {
        "Question": "What is the capital of Uganda?",
        "choices": ["A. Kampala", "B. Nairobi",  "C. Kigali", "D. Dar es Salaam"],
        "correct_answer": "A"}

Question =[

     "Which data type is used to store True or False values?":
     "choices": ["A. String", "B. Integer", "C. Boolean", "D. Float"],
     "correct_answer": "C"}

 Question = [
        "What is the output of 2 + 3 * 4?":
        "choices": ["A. 20", "B. 14", "C. 24", "D. 10"],
        "correct_answer": "B"}

Question = [
    "Which keyword is used to define a function in Python?":
    "choices": ["A. func", "B. def", "C. function", "D. define"],   
    "correct_answer": "B"}

    ###
    Display each question one by one using input() to collect answers
    ###
    for question in questions:
    print("\n" + question["question"])  
    for choice in question["choices"]:
        print(choice)   
    user_answer = input("Your answer (A,B,C,D): ").upper()
    Print("Your answer: " + user_answer)

    ###
    Use if statements to compare user answers to correct ones and assign scores
    ###
    if user_answer == question["correct_answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is: " + question["correct_answer"])

        #Display final score at the end of the quiz
print("\nQuiz Completed! Your final score is: " + str(score) + "/" + str(len(questions)))    
print("Your final score is: " + str(score) + "/" + str(len(questions)))

#Loop through the questions and display them one by one
score = 0
for question in questions:
    print("\n" + question["question"])  
    for choice in question["choices"]:
        print(choice)   
    user_answer = input("Your answer (A,B,C,D): ").upper()
    print("Your answer: " + user_answer)

    #Check if the user's answer is correct and update the score
    if user_answer == question["correct_answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is: " + question["correct_answer"])
#Display final score at the end of the quiz
print("\nQuiz Completed! Your final score is: " + str(score) + "/" + str(len(questions)))

#Provide feedback based on the score
if score == len(questions):
    print("Excellent! You got all the answers right!")
elif score >= len(questions) / 2:
    print("Good job! You scored above average.")
else:
    print("Better luck next time! Keep practicing to improve your score.")

    #Features to implement:
    use random.shuffle()to mix question order.
    random.shuffle(questions)
    #score starts at 0
    score = 0
    #Loop through the questions and display them one by one
    for question in questions:
        print("\n" + question["question"])  
        for choice in question["choices"]:
            print(choice)   
        user_answer = input("Your answer (A,B,C,D): ").upper()
        print("Your answer: " + user_answer)

        #Check if the user's answer is correct and update the score
        if user_answer == question["correct_answer"]:
            print("Correct!")
            score += 1
        else:
            print("Wrong! The correct answer is: " + question["correct_answer"])
    #Display final score at the end of the quiz
    print("\nQuiz Completed! Your final score is: " + str(score) + "/" + str(len(questions)))

    #Provide feedback based on the score
    if score == len(questions):
        print("Excellent! You got all the answers right!")
    elif score >= len(questions) / 2:
        print("Good job! You scored above average.")
    else:
        print("Better luck next time! Keep practicing to improve your score."

#Keep track of score and give feedback: (“Excellent”, “Good”, “Try Again” based on score).
calculate score as a percentage and provide feedback based on the percentage score.
total_questions = len(questions)
percentage_score = (score / total_questions) * 100
print("\nYour percentage score is: " + str(percentage_score) + "%")
if percentage_score == 100:
    print("Excellent! You got all the answers right!")
elif percentage_score >= 50:
    print("Good job! You scored above average.")
else:
    print("Better luck next time! Keep practicing to improve your score.")

#Use try/except to handle invalid input.
try:
    user_answer = input("Your answer (A,B,C,D): ").upper()
    if user_answer not in ["A", "B", "C", "D"]:
        raise ValueError("Invalid input! Please enter A, B, C, or D.")
except ValueError as e:
    print(e)
#check if the user's answer is correct and update the score
if user_answer == question["correct_answer"]:
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is: " + question["correct_answer"])

    #calculate score as a percentage and provide feedback based on the percentage score.
total_questions = len(questions)
percentage_score = (score / total_questions) * 100
print("\nYour percentage score is: " + str(percentage_score) + "%")
if percentage_score == 100:
    print("Excellent! You got all the answers right!")
elif percentage_score >= 50:
    print("Good job! You scored above average.")
else:
    print("Better luck next time! Keep practicing to improve your score.")







