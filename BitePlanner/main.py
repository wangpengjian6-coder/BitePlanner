from data_loader import load_meals
from history import show_history
from ui import run_recommender, show_meal_database


def main():
    print("==============================")
    print("          BitePlanner")
    print("    Student Meal Suggestion")
    print("==============================")

    meals = load_meals("meals.csv")

    if len(meals) == 0:
        return

    while True:
        print("\nMain Menu")
        print("1. Get a meal suggestion")
        print("2. View suggestion history")
        print("3. View meal database")
        print("4. Exit")

        choice = input("> ").strip()

        if choice == "1":
            run_recommender(meals)
        elif choice == "2":
            show_history()
        elif choice == "3":
            show_meal_database(meals)
        elif choice == "4":
            print("Thank you for using BitePlanner!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
