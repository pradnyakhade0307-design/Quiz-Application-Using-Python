print("===== Science Quiz =====\n")

score = 0

questions = [
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["a) Earth", "b) Mars", "c) Venus", "d) Jupiter"],
        "answer": "b"
    },
    {
        "question": "What is H2O commonly known as?",
        "options": ["a) Salt", "b) Water", "c) Oxygen", "d) Hydrogen"],
        "answer": "b"
    },
    {
        "question": "Which gas do plants absorb?",
        "options": ["a) Oxygen", "b) Nitrogen", "c) Carbon Dioxide", "d) Helium"],
        "answer": "c"
    },
    {
        "question": "How many bones are in an adult human body?",
        "options": ["a) 206", "b) 201", "c) 210", "d) 220"],
        "answer": "a"
    }
]

for i, q in enumerate(questions, start=1):
    print(f"Question {i}: {q['question']}")

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer: ").lower()

    if answer == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print("Wrong!\n")

print(f"Final Score: {score}/4")
