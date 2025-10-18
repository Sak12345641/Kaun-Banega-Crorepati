
questions = [
    "1️Which of the following is a mutable data type in Python?",
    "2️What is the output of: print(2 * 3 * 2)?",
    "3️Which keyword is used to define a function in Python?",
    "4️Which of the following is NOT a valid Python data type?",
    "5️What will be the output of: print(type([]))?",
    "6️What is the correct file extension for Python files?",
    "7️Which of the following is used for single-line comments in Python?",
    "8️What is the output of: print(bool(0))?",
    "9️Which module in Python supports regular expressions?",
    "10 What will be the output of: print('Python'[::-1])?"
]

options = [
    ["A. List", "B. Tuple", "C. String", "D. Integer"],
    ["A. 64", "B. 512", "C. 8", "D. Error"],
    ["A. func", "B. def", "C. function", "D. define"],
    ["A. int", "B. str", "C. float", "D. real"],
    ["A. <class 'tuple'>", "B. <class 'list'>", "C. <class 'dict'>", "D. <class 'set'>"],
    ["A. .py", "B. .python", "C. .pt", "D. .p"],
    ["A. //", "B. /*", "C. #", "D. <!-- -->"],
    ["A. True", "B. False", "C. 1", "D. 0"],
    ["A. regex", "B. re", "C. expression", "D. match"],
    ["A. nohtyP", "B. Python", "C. error", "D. None"]
]


answers = ['A', 'C', 'B', 'D', 'B', 'A', 'C', 'B', 'B', 'A']

prizes = [1000, 2000, 4000, 8000, 16000, 32000, 64000, 125000, 250000, 500000]


total = 0

print(" Welcome to Kaun Banega Crorepati — Programming Edition \n")


for i in range(len(questions)):
    print(questions[i])
    for opt in options[i]:
        print(opt)

    
    while True:
        ans = input("Enter your answer (A/B/C/D) or 'Q' to quit: ").strip().upper()
        if ans in ['A', 'B', 'C', 'D', 'Q']:
            break
        else:
            print(" Invalid input! Please enter A, B, C, D, or Q.\n")

    if ans == 'Q':
        print(f"\nYou quit the game with ₹{total}.")
        break

    if ans == answers[i]:
        print(" Correct Answer!")
        total = prizes[i]
        print(f"You have won ₹{total}\n")
    else:
        print(" Wrong Answer!")
        print(f"You are taking home ₹{total}.")
        break

print(f"\n You are taking home ₹{total}! ")
print("Thank you for playing KBC — Programming Edition!")
