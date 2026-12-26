from pathlib import Path

from pydantic import BaseModel, Field

from common.runtime import ActivityError, client, run, timed


class Ingredient(BaseModel):
    amount: float = Field(description="Quantity as a decimal number")
    unit: str = Field(description="Measurement unit, or an empty string for counts")
    name: str = Field(description="Ingredient name without quantity or unit")


class Recipe(BaseModel):
    title: str
    ingredients: list[Ingredient]
    instructions: list[str]


def get_recipe_from_text(recipe_text: str) -> Recipe:
    with timed("OpenAI recipe extraction"):
        response = client().responses.parse(
            model="gpt-4o-mini",
            instructions="Extract the recipe, keeping the steps in order.",
            input=recipe_text,
            text_format=Recipe,
        )
    recipe = response.output_parsed
    if not recipe or not recipe.ingredients or not recipe.instructions:
        raise ActivityError("Incomplete recipe returned.")
    return recipe


def main():
    path = Path(__file__).with_name("mac_and_cheese_recipe.txt")
    if not path.is_file():
        raise ActivityError("Missing mac_and_cheese_recipe.txt beside main.py.")
    recipe = get_recipe_from_text(path.read_text(encoding="utf-8"))
    print(recipe.model_dump_json(indent=2))
    return "recipe.json", recipe.model_dump(mode="json")


if __name__ == "__main__":
    run(__file__, main)
