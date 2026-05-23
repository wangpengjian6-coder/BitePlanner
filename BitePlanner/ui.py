from recommender import rank_meals, choose_final_meal
from history import save_history


def get_choice(question, options):
    while True:
        print("\n" + question)
        print("Options:", ", ".join(options))
        answer = input("> ").strip().lower()

        if answer in options:
            return answer

        print("Invalid input. Please choose one of the listed options.")


def get_available_ingredients():
    print("\nEnter ingredients you already have.")
    print("Example: chicken, rice, egg")
    print("If you do not want to enter any, press Enter.")

    user_input = input("> ").strip().lower()

    if user_input == "":
        return []

    ingredients = user_input.split(",")

    cleaned_ingredients = []
    for item in ingredients:
        cleaned_ingredients.append(item.strip())

    return cleaned_ingredients


def show_shopping_list(meal, available_ingredients):
    """Show ingredients still needed to make the recommended meal."""
    print("\nShopping List:")

    items_to_buy = []
    for ingredient in meal.ingredients:
        if ingredient not in available_ingredients:
            items_to_buy.append(ingredient)

    if len(items_to_buy) == 0:
        print("You already have all the ingredients!")
    else:
        for item in items_to_buy:
            print("-", item)


def show_top_three(ranked_meals):
    print("\nTop 3 matches:")

    limit = 3
    if len(ranked_meals) < 3:
        limit = len(ranked_meals)

    for i in range(limit):
        meal = ranked_meals[i][0]
        score = ranked_meals[i][1]
        print(str(i + 1) + ".", meal.name, "- Score:", score)


def explain_suggestion(reasons):
    print("\nWhy this meal?")

    if len(reasons) == 0:
        print("This was the closest option in the meal database.")
    else:
        print("It matches: " + ", ".join(reasons) + ".")


def show_meal_database(meals):
    print("\n===== Meal Database =====")

    for meal in meals:
        print(
            meal.name,
            "| cuisine:", meal.cuisine,
            "| goal:", meal.goal,
            "| calories:", str(meal.calories) + " kcal",
            "| protein:", str(meal.protein) + "g",
            "| time:", str(meal.cooking_time) + " min"
        )


def run_recommender(meals):
    cuisine = get_choice(
        "What type of food do you want?",
        ["any", "chinese", "korean", "fitness", "mexican", "american", "italian"]
    )

    mood = get_choice(
        "How do you feel today?",
        ["happy", "sad", "stressed", "tired", "calm", "busy"]
    )

    hunger = get_choice(
        "How hungry are you?",
        ["low", "medium", "high"]
    )

    spicy = get_choice(
        "Do you want spicy food?",
        ["yes", "no"]
    )

    budget = get_choice(
        "What is your budget?",
        ["low", "medium", "high"]
    )

    goal = get_choice(
        "What is your fitness goal?",
        ["weight loss", "balanced", "muscle gain"]
    )

    available_ingredients = get_available_ingredients()

    ranked_meals = rank_meals(
        meals,
        cuisine,
        mood,
        hunger,
        spicy,
        budget,
        goal,
        available_ingredients
    )

    final_choice = choose_final_meal(ranked_meals)
    meal = final_choice[0]
    score = final_choice[1]
    reasons = final_choice[2]

    print("\n==============================")
    print("       BitePlanner Result")
    print("==============================")

    show_top_three(ranked_meals)
    meal.show_details()

    print("\nFinal match score:", score)
    explain_suggestion(reasons)


    show_shopping_list(meal, available_ingredients)

    save_history(meal, score, cuisine, mood, hunger, spicy, budget, goal)

    print("\nThis suggestion has been saved to history.csv.")

