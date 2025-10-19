from typing import List, Dict


def prepare_context_for_llm(query: str, items: List[Dict]) -> str:
    if not items:
        return "No relevant food items found."

    context_parts = []
    context_parts.append(
        "Based on your query, here are the most relevant food options from our database:"
    )
    context_parts.append("")

    for i, item in enumerate(items, start=1):
        food_context = []
        food_context.append(f"Option {i}: {item['food_name']}")
        food_context.append(f"  - Description: {item['food_description']}")
        food_context.append(f"  - Cuisine Type: {item['cuisine_type']}")
        food_context.append(
            f"  - Calories : {item['food_calories_per_serving']} per serving"
        )

        if item.get("food_ingredients"):
            ingredients = item.get("food_ingredients", [])
            if isinstance(ingredients, list):
                food_context.append(f"  - Ingredients: {', '.join(ingredients)}")
            else:
                food_context.append(f"  - Ingredients: {ingredients}")

        if item.get("food_health_benefits"):
            food_context.append(f"  - Health Benefits: {item['food_health_benefits']}")

        if item.get("cooking_method"):
            food_context.append(f"  - Cooking Method: {item['cooking_method']}")

        if item.get("taste_profile"):
            food_context.append(f"  - Taste Profile: {item['taste_profile']}")

        food_context.append(
            f"  - Similarity Score: {item['similarity_score']*100:.2f}%"
        )
        food_context.append("")

        context_parts.extend(food_context)

    return "\n".join(context_parts)
