from typing import List, Dict


def populate_similarity_collection(collection, items: List[Dict]):
    documents = []
    metadatas = []
    ids = []

    used_ids = set()

    for i, food in enumerate(items):
        text = f"Name : {food.get('food_name', '')}. "
        text += f"Description : {food.get('food_description', '')}. "
        text += f"Ingredients : {', '.join(food.get('food_ingredients', []))}. "
        text += f"Cuisine : {food.get('cuisine_type', 'Unknown')}. "
        text += f"Cooking Method : {food.get('cooking_method', '')}. "

        taste_profile = food.get("taste_profile", "")
        if taste_profile:
            text += f" Taste and features : {taste_profile}. "

        health_benefit = food.get("food_health_benefits", "")
        if health_benefit:
            text += f"Health benefits : {health_benefit}. "

        food_nutiritional_factors = food.get("food_nutritional_factors", "")
        if food_nutiritional_factors:
            text += f" Nutritional factors : {food_nutiritional_factors}. "

        base_id = str(food.get("food_id", i))
        unique_id = base_id
        counter = 1
        while unique_id in used_ids:
            unique_id = f"{base_id}_{counter}"
            counter += 1
        used_ids.add(unique_id)
        ids.append(unique_id)
        documents.append(text)

        metadatas.append(
            {
                "name": food.get("food_name", ""),
                "cuisine_type": food.get("cuisine_type", "Unknown"),
                "ingredients": ",".join(food.get("food_ingredients", [])),
                "calories": food.get("food_calories_per_serving", 0),
                "description": food.get("food_description", ""),
                "cooking_method": food.get("cooking_method", ""),
                "health_benefits": food.get("food_health_benefits", ""),
                "taste_profile": food.get("taste_profile", ""),
            }
        )
    collection.add(documents=documents, metadatas=metadatas, ids=ids)
    print(f"Added {len(documents)} food items to the similarity collection.")


def perform_similarity_search(collection, query: str, n_results: int = 5):
    try:
        results = collection.query(
            query_texts=[query],
            n_results=n_results,
        )

        if not results or not results["ids"] or not results["ids"][0]:
            print("No results found.")
            return []

        similiar_items = []
        for i in range(len(results["ids"][0])):
            metadata = results["metadatas"][0][i]
            similarity_score = 1 - results["distances"][0][i]

            item = {
                "food_id": results["ids"][0][i],
                "food_name": metadata.get("name", ""),
                "food_description": metadata.get("description", ""),
                "cuisine_type": metadata.get("cuisine_type", "Unknown"),
                "food_calories_per_serving": metadata.get("calories", 0),
                "similarity_score": similarity_score,
                "distance": results["distances"][0][i],
            }
            similiar_items.append(item)

        return similiar_items
    except Exception as e:
        print(f"Error during similarity search: {e}")
        return []


def perform_filtered_similarity_search(
    collection,
    query: str,
    cuisine_filter: str,
    max_calories: int = 0,
    n_results: int = 5,
):
    where_clause = None

    filters = []
    if cuisine_filter:
        filters.append({"cuisine_type": {"$eq": cuisine_filter}})
    if max_calories is not None:
        filters.append({"food_calories_per_serving": {"$lte": max_calories}})

    if len(filters) == 1:
        where_clause = filters[0]
    elif len(filters) > 1:
        where_clause = {"$and": filters}

    try:
        results = collection.query(
            query_texts=[query],
            n_results=n_results,
            where=where_clause,
        )

        if not results or not results["ids"] or not results["ids"][0]:
            print("No results found.")
            return []
        similar_items = []
        for i in range(len(results["ids"][0])):
            metadata = results["metadatas"][0][i]
            similarity_score = 1 - results["distances"][0][i]

            item = {
                "food_id": results["ids"][0][i],
                "food_name": metadata.get("name", ""),
                "food_description": metadata.get("description", ""),
                "cuisine_type": metadata.get("cuisine_type", "Unknown"),
                "food_calories_per_serving": metadata.get("calories", 0),
                "similarity_score": similarity_score,
                "distance": results["distances"][0][i],
            }
            similar_items.append(item)
        return similar_items
    except Exception as e:
        print(f"Error during filtered similarity search: {e}")
        return []
