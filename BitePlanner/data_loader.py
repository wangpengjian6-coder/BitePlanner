import csv
from meal import Meal


def load_meals(filename):
    meals = []

    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                meal = Meal(
                    row["name"],
                    row["cuisine"],
                    row["mood"],
                    row["hunger"],
                    row["spicy"],
                    row["budget"],
                    row["goal"],
                    row["calories"],
                    row["cooking_time"],
                    row["protein"],
                    row["ingredients"]
                )
                meals.append(meal)

    except FileNotFoundError:
        print("Error: meals.csv was not found.")
        print("Please make sure main.py and meals.csv are in the same folder.")
    except KeyError:
        print("Error: meals.csv has the wrong column names.")
        print("Please use the meals.csv file provided with this program.")

    return meals
