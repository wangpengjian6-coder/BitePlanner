import random


def calculate_score(meal, cuisine, mood, hunger, spicy, budget, goal, available_ingredients):
    score = 0
    matched_reasons = []

    if cuisine == "any" or meal.cuisine == cuisine:
        score += 3
        if cuisine != "any":
            matched_reasons.append("cuisine")

    if meal.mood == mood:
        score += 2
        matched_reasons.append("mood")

    if meal.hunger == hunger:
        score += 2
        matched_reasons.append("hunger level")

    if meal.spicy == spicy:
        score += 2
        matched_reasons.append("spicy preference")

    if meal.budget == budget:
        score += 2
        matched_reasons.append("budget")

    if meal.goal == goal:
        score += 3
        matched_reasons.append("fitness goal")

    ingredient_matches = 0
    for ingredient in available_ingredients:
        if ingredient in meal.ingredients:
            score += 4
            ingredient_matches += 1

    if ingredient_matches > 0:
        matched_reasons.append(str(ingredient_matches) + " ingredient(s) you already have")

    if goal == "weight loss" and meal.calories <= 500:
        score += 1
        matched_reasons.append("lower calories")

    if goal == "muscle gain" and meal.protein >= 35:
        score += 1
        matched_reasons.append("higher protein")

    if hunger == "low" and meal.cooking_time <= 15:
        score += 1
        matched_reasons.append("quick to cook")

    return score, matched_reasons


def rank_meals(meals, cuisine, mood, hunger, spicy, budget, goal, available_ingredients):
    ranked_meals = []

    for meal in meals:
        score, reasons = calculate_score(
            meal,
            cuisine,
            mood,
            hunger,
            spicy,
            budget,
            goal,
            available_ingredients
        )

        ranked_meals.append([meal, score, reasons])

    ranked_meals.sort(key=lambda item: item[1], reverse=True)
    return ranked_meals


def choose_final_meal(ranked_meals):
    best_score = ranked_meals[0][1]

    top_candidates = []
    for item in ranked_meals:
        if item[1] == best_score:
            top_candidates.append(item)

    return random.choice(top_candidates)

