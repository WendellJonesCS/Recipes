import requests

# Best practice would be creating a .env file to store API key within project directory
API_KEY = ""

SUPPORTED_DIETS = [
        "Gluten Free",
        "Ketogenic",
        "Vegetarian",
        "Lacto-Vegetarian",
        "Ovo-Vegetarian",
        "Vegan",
        "Pescetarian",
        "Paleo",
        "Primal",
        "Low Fodmap",
        "Whole30"
    ]

URL = "https://api.spoonacular.com/recipes/complexSearch"


def main():
    diet = get_diet()

    while True:
        try:
            recipe_amount = int(input("How many recipes do you want? "))
            break
        except ValueError:
            print("Invalid integer. Try again")

    while True:
        ingredients = input("What ingredients do you have? ").lower().strip()
        if all(c.isalpha() or c in ", " for c in ingredients):
            break
        else:
            print("Invalid ingredients. Use only letters and commas.")

    ingredients = ingredients.replace(" ", ",")

    recipes = get_recipes(diet, recipe_amount, ingredients)

    if not recipes:
        print("No recipes found.")
        return

    while True:
        try:
            choice = int(input("Which recipe do you want instructions for? "))
            if 1 <= choice <= len(recipes):
                recipe_id = recipes[choice-1]["id"]
                recipe_instructions(recipe_id)
                break
            else:
                print("Choose a number from the list.")
        except ValueError:
            print("Enter a valid number.")


def get_diet():
    print("Supported Diets:")
    for i in range(len(SUPPORTED_DIETS)):
        print(f"{i+1}) {SUPPORTED_DIETS[i]}")

    while True:
        diet = input("Select your diet: ").strip().title()
        if diet in SUPPORTED_DIETS:
            return diet
        print(f"Try Again...{diet} not supported")


def get_recipes(diet, amount, ingredients):
    params = {
        "apiKey": API_KEY,
        "diet": diet,
        "number": amount,
        "includeIngredients": ingredients,
    }

    response = requests.get(URL, params=params)

    if response.status_code == 200:
        data = response.json()

        recipes = data["results"]

        for i, result in enumerate(recipes, start=1):
            print(f"{i}) {result['title']}")

        return recipes

    else:
        print("Error:", response.status_code)
        print(response.text)
        return None


def recipe_instructions(recipe_id):
    url = f"https://api.spoonacular.com/recipes/{recipe_id}/analyzedInstructions"

    params = {
        "apiKey": API_KEY
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()

        if not data:
            print("No instructions available.")
            return

        print("\nInstructions:\n")

        steps = data[0]["steps"]

        for step in steps:
            print(f"Step {step['number']}: {step['step']}")

    else:
        print("Error:", response.status_code)
        print(response.text)


if __name__ == "__main__":
    main()
