class Meal:
    def __init__(self, name, cuisine, mood, hunger, spicy, budget, goal,
                 calories, cooking_time, protein, ingredients):
        self.name = name
        self.cuisine = cuisine
        self.mood = mood
        self.hunger = hunger
        self.spicy = spicy
        self.budget = budget
        self.goal = goal
        self.calories = int(calories)
        self.cooking_time = int(cooking_time)
        self.protein = int(protein)
        self.ingredients = ingredients.split(";")

    def show_details(self):
        print("\nRecommended meal:", self.name)
        print("Cuisine:", self.cuisine)
        print("Estimated calories:", self.calories, "kcal")
        print("Cooking time:", self.cooking_time, "minutes")
        print("Protein:", self.protein, "g")
        print("Ingredients:")

        for item in self.ingredients:
            print("-", item)
