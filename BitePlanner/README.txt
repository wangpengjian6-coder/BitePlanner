BitePlanner - Student Meal Suggestion System
============================================

Description:
BitePlanner is a Python program designed to help students decide what to eat
based on their current mood, hunger level, budget, fitness goal, and the
ingredients they already have at home. Instead of spending time thinking
about what to cook, students can answer a few simple questions and receive
a personalised meal suggestion with a full breakdown of nutritional information
and a shopping list for any ingredients they still need.

Target Audience:
University students who want quick, practical meal ideas that match their
lifestyle, budget, and health goals.

How It Works:
The program reads meal data from a CSV file and uses a scoring system to
rank each meal based on how closely it matches the user's preferences.
The highest-scoring meal is selected, along with the top 3 matches,
a score explanation, and a personalised shopping list.

Main Features:
- Reads meal data from meals.csv
- Collects user preferences: cuisine, mood, hunger level, spicy preference,
  budget, and fitness goal
- Accepts a list of ingredients the user already has at home
- Uses a multi-criteria scoring system to rank all meals
- Displays the top 3 matching meals
- Shows the selected meal with estimated calories, cooking time,
  protein content, and a full ingredient list
- Generates a shopping list showing only the ingredients the user still needs
- Saves every suggestion result to history.csv for future reference
- Allows the user to view their full suggestion history
- Allows the user to browse the complete meal database

How to Run:
1. Make sure all project files are placed in the same folder.
2. Open the folder in a Python editor or terminal.
3. Run the following command:

   python3 main.py

Required Files:
- main.py          (entry point, displays menu)
- meal.py          (Meal class definition)
- data_loader.py   (reads meals.csv into Meal objects)
- recommender.py   (scoring and ranking logic)
- history.py       (saves and displays suggestion history)
- ui.py            (user input, output display, shopping list)
- meals.csv        (meal database)

Files Created Automatically:
- history.csv      (created after the first suggestion result is made)

Programming Concepts Used:
- Variables and data types
- Conditional statements
- Loops
- Lists and list operations
- Classes and objects
- Functions with parameters and return values
- File I/O using the built-in csv module
- Input validation with loops
- Multi-criteria scoring algorithm
- Splitting a program into multiple modules

Advanced Concepts:
1. Object-Oriented Programming - The Meal class stores meal details such as
   name, cuisine, mood, calories, protein, cooking time, and ingredients.
   Meal objects are created dynamically from CSV data.

2. File I/O with CSV - The program reads meal information from meals.csv
   and saves each suggestion result to history.csv.

3. Multi-Criteria Scoring Algorithm - The program compares the user's answers
   with each meal's attributes, including cuisine, mood, hunger level, spicy
   preference, budget, fitness goal, and available ingredients. It gives scores
   to each meal and ranks them to find the best match.

Notes:
This project does not require any external Python libraries.
It only uses built-in Python modules: csv, random, and datetime.