"""
Given an array of recipe ingredients and a number to scale the recipe,
return an array with the quantities scaled accordingly.

Each item in the given array will be a string in the format:
"quantity unit ingredient". For example "2 C Flour".

Scale the quantity by the given number.
Do not include any trailing zeros and do not convert any units.

Return the scaled items in the same order they are given.
"""


def scale_recipe(ingredients, scale):
    scaled_ingredients = []
    for i in ingredients:
        split_ingredients = i.split(" ", 1)
        ingredient = split_ingredients[1]
        scaled_portion = float(split_ingredients[0]) * scale
        if scaled_portion % 1 == 0:
            scaled_portion = int(scaled_portion)
        final_string = f"{scaled_portion} {ingredient}"
        scaled_ingredients.append(final_string)
    return scaled_ingredients


print(scale_recipe(["2 C Flour", "1.5 T Sugar"], 2))
