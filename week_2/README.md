# Week 2 - Recipe ingredients

Follow the [root setup](../README.md) and set `OPENAI_API_KEY` in the root `.env`.
From the repository root in PowerShell, run

```powershell
py -3.14 -m week_2.recipe_ingredients.main
```

The script reads the bundled macaroni and cheese recipe and prints validated JSON.
Each ingredient has an amount, unit and name. Timing and errors go to `recipe_ingredients/logs/`.
The full recipe is saved in `recipe_ingredients/output/recipe.json`.
