import random
import threading
import os

# Function for timed input
def timed_input(prompt, timeout=10):
    answer = [None]

    def get_input():
        answer[0] = input(prompt)

    thread = threading.Thread(target=get_input)
    thread.daemon = True
    thread.start()
    thread.join(timeout)

    if thread.is_alive():
        print("\n⏰ Time's up! No answer recorded.")
        return None
    return answer[0]

# Function to run a quiz round
def run_quiz(level_name, questions):
    print(f"\n=== {level_name} Level ===")
    random.shuffle(questions)
    score = 0

    print("⏳ You have 10 seconds per question!\n")

    for i, q_data in enumerate(questions, 1):
        q = q_data["q"]
        options = q_data["options"][:]
        correct = q_data["answer"]

        random.shuffle(options)
        option_map = {letter: option for letter, option in zip("ABCD", options)}

        print(f"\nQ{i}. {q}")
        for letter, option in option_map.items():
            print(f"{letter}. {option}")

        user_ans = timed_input("Your answer (A/B/C/D): ", timeout=10)

        if user_ans is None:
            print(f"❌ Missed! Correct answer: {correct}")
        elif user_ans.strip().upper() in option_map and option_map[user_ans.strip().upper()] == correct:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer: {correct}")

    print(f"\n🎯 {level_name} Score: {score}/{len(questions)}")
    return score

# Function to read high score from file
def load_high_score():
    if not os.path.exists("highscore.txt"):
        return ("None", 0)
    with open("highscore.txt", "r") as f:
        data = f.read().strip().split(",")
        if len(data) == 2:
            return (data[0], int(data[1]))
    return ("None", 0)

# Function to save high score
def save_high_score(level, score):
    with open("highscore.txt", "w") as f:
        f.write(f"{level},{score}")

def quiz_game():
    print("=== Welcome to the Quiz Adventure Game ===")
    print("Unlock harder levels by scoring at least 2/3 in each round!\n")

    # Load previous high score
    high_level, high_score = load_high_score()
    print(f"📜 Current High Score: Level {high_level}, Score {high_score}\n")

    # Question bank by level
    levels = {
        "Easy": [
            {"q": "What is 2 + 2?", "options": ["3", "4", "5", "6"], "answer": "4"},
            {"q": "Which color is the sky?", "options": ["Blue", "Red", "Green", "Yellow"], "answer": "Blue"},
            {"q": "Which animal barks?", "options": ["Cat", "Dog", "Cow", "Sheep"], "answer": "Dog"}
        ],
        "Medium": [
            {"q": "What is the capital of France?", "options": ["Paris", "London", "Rome", "Madrid"], "answer": "Paris"},
            {"q": "Which planet is known as the Red Planet?", "options": ["Earth", "Mars", "Venus", "Jupiter"], "answer": "Mars"},
            {"q": "Who developed Python programming language?", "options": ["Elon Musk", "Dennis Ritchie", "Guido van Rossum", "Bill Gates"], "answer": "Guido van Rossum"}
        ],
        "Hard": [
            {"q": "In which year was Python first released?", "options": ["1989", "1991", "1995", "2000"], "answer": "1991"},
            {"q": "Which data structure uses LIFO?", "options": ["Queue", "Stack", "List", "Tree"], "answer": "Stack"},
            {"q": "What is the time complexity of binary search?", "options": ["O(n)", "O(log n)", "O(n^2)", "O(1)"], "answer": "O(log n)"}
        ]
    }

    total_score = 0
    last_level = "Easy"

    for level_name, questions in levels.items():
        score = run_quiz(level_name, questions)
        total_score += score
        last_level = level_name

        if score < 2:  # fail condition
            print(f"\n❌ You didn’t pass the {level_name} level. Game Over!")
            break
        else:
            print(f"✅ You passed {level_name} Level! Unlocking next...\n")
    else:
        print("🏆 Congratulations! You completed all levels and WON the game!")

    # Update high score if beaten
    if total_score > high_score:
        print(f"\n🎉 New High Score! You scored {total_score} points at {last_level} level.")
        save_high_score(last_level, total_score)
    else:
        print(f"\n📌 Your Score: {total_score} (High Score is still {high_score})")

# Run game
quiz_game()
