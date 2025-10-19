from typing import List, Dict
import json


def load_data(file_path: str) -> List[Dict]:
    try:
        with open(file_path, "r") as file:
            food_data = json.load(file)

        for i, item in enumerate(food_data):
            if "food_id" not in item:
                item["food_id"] = str(i + 1)
            else:
                item["food_id"] = str(item["food_id"])

            if "food_ingredients" not in item:
                item["food_ingredients"] = []
            if "food_description" not in item:
                item["food_description"] = ""
            if "cuisine_type" not in item:
                item["cuisine_type"] = "Unknown"
            if "food_calories_per_serving" not in item:
                item["food_calories_per_serving"] = 0

            if "food_features" in item and isinstance(item["food_features"], dict):
                taste_features = []
                for _, value in item["food_features"].items():
                    if value:
                        taste_features.append(str(value))
                item["taste_profile"] = ", ".join(taste_features)
            else:
                item["taste_profile"] = ""

            if "food_nutritional_factors" in item and isinstance(
                item["food_nutritional_factors"], dict
            ):
                item["food_nutritional_factors"] = ",".join(
                    [f"{k} : {v} " for k, v in item["food_nutritional_factors"].items()]
                )
            else:
                item["food_nutritional_factors"] = ""

            print(
                f"Loaded food item: {item['food_id']} - {item.get('food_name', 'Unnamed')}"
            )
        return food_data
    except Exception as e:
        print(f"Error loading data from {file_path}: {e}")
        return []
