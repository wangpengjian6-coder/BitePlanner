import csv
from datetime import datetime


def save_history(meal, score, cuisine, mood, hunger, spicy, budget, goal):
    filename = "history.csv"
    file_exists = False

    try:
        with open(filename, "r"):
            file_exists = True
    except FileNotFoundError:
        file_exists = False

    with open(filename, "a", newline="") as file:
        fieldnames = [
            "time", "meal", "score", "cuisine", "mood",
            "hunger", "spicy", "budget", "goal"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file_exists == False:
            writer.writeheader()

        writer.writerow({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "meal": meal.name,
            "score": score,
            "cuisine": cuisine,
            "mood": mood,
            "hunger": hunger,
            "spicy": spicy,
            "budget": budget,
            "goal": goal
        })


def show_history():
    print("\n===== Suggestion History =====")

    try:
        with open("history.csv", "r") as file:
            reader = csv.DictReader(file)
            count = 0

            for row in reader:
                count += 1
                print(
                    str(count) + ".",
                    row["time"],
                    "-",
                    row["meal"],
                    "- Score:",
                    row["score"]
                )

            if count == 0:
                print("No history yet.")

    except FileNotFoundError:
        print("No history yet.")
