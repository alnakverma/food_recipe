import requests
from langchain_core.tools import tool


# Helper API caller
def try_api(ingredients):
    url = f"https://www.themealdb.com/api/json/v1/1/filter.php?i={ingredients}"
    res = requests.get(url).json()
    return res.get("meals")


# LangChain Tool
@tool
def recipe_finder(query: str) -> str:
    """
    Finds recipes using ingredients from TheMealDB open-source API.
    Accepts multiple ingredients and returns cooking instructions.

    """

    words = query.lower().split()

    # try all ingredients together
    meals = try_api(",".join(words))

    # fallback → try single ingredients
    if not meals:
        for w in words:
            meals = try_api(w)
            if meals:
                break

    if not meals:
        return "No recipe found."

    meal_name = meals[0]["strMeal"]

    detail = requests.get(
        f"https://www.themealdb.com/api/json/v1/1/search.php?s={meal_name}"
    ).json()["meals"][0]

    instructions = detail["strInstructions"]

    return f"""
🍽 Dish: {meal_name}

📖 Instructions:
{instructions}
"""


# Public wrapper
def fetch_recipe(query: str):
    return recipe_finder.invoke(query)
