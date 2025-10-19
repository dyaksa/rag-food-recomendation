from module.collection import create_collection
from module.load_data import load_data
from module.similarity import (
    perform_filtered_similarity_search,
    perform_similarity_search,
    populate_similarity_collection,
)


def main():
    """Main function for advanced search demonstrations"""
    try:
        print("🔬 Advanced Food Search System")
        print("=" * 50)
        print("Loading food database with advanced filtering capabilities...")

        food_items = load_data("data/food_data.json")
        print(f"✅ Loaded {len(food_items)} food items.")

        collection_name = "advanced_food_search_collection"
        collection = create_collection(
            collection_name=collection_name,
            collection_metadata={"description": "Advanced food search collection"},
        )

        populate_similarity_collection(collection, food_items)
        print(f"✅ Populated collection '{collection_name}' with food items.")

        interactive_advanced_search(collection)
    except Exception as e:
        print(f"❌ Error initializing the system: {e}")


def perform_combined_filtered_search(collection):
    print("\n🎯 Combined search")
    print("-" * 50)

    cusine_filter = [
        "Italian",
        "Thai",
        "Mexican",
        "Indian",
        "Japanese",
        "French",
        "Mediterranean",
        "American",
        "Health Food",
        "Dessert",
    ]

    print("Available Cuisines:")
    for i, cuisine in enumerate(cusine_filter, start=1):
        print(f"  {i}. {cuisine}")

    query = input("Enter food name or description to search: ").strip()
    cuisine_choice = input(
        "Enter cuisine type to filter by (or press Enter to skip): "
    ).strip()
    calorie_input = input(
        "Enter maximum calories per serving (or press Enter to skip): "
    ).strip()

    if not query:
        print("⚠️ Please enter a valid search query.")
        return

    cuisine_filter = ""
    if cuisine_choice.isdigit():
        idx = int(cuisine_choice) - 1
        if 0 <= idx < len(cusine_filter):
            cuisine_filter = cusine_filter[idx]
    else:
        cuisine_filter = cuisine_choice

    max_calories = 0
    if calorie_input.isdigit():
        max_calories = int(calorie_input)

    print(
        f"\n🔍 Searching for '{query}' with cuisine '{cuisine_filter}' and max calories '{max_calories}'..."
    )

    results = perform_filtered_similarity_search(
        collection=collection,
        query=query,
        cuisine_filter=cuisine_filter,
        max_calories=max_calories,
        n_results=5,
    )

    for i, food in enumerate(results, start=1):
        percentage_score = food["similarity_score"] * 100
        print(f"\n{i}  🍽️  {food['food_name']}")
        print(f"   📊 Match Score: {percentage_score:.1f}%")
        print(f"   🏷️  Cuisine: {food['cuisine_type']}")
        print(f"   🔥 Calories: {food['food_calories_per_serving']} per serving")
        print(f"   📝 Description: {food['food_description']}")

        if i < len(results):
            print("-" * 50)

    print("\n" + "=" * 50)


def perform_basic_search(collection):
    query = input("Enter food name or description to search: ").strip()
    results = perform_similarity_search(collection=collection, query=query, n_results=5)

    if not query:
        print("⚠️ Please enter a valid search query.")
        return

    if len(results) == 0:
        print("No similar food items found.")
        return
    print("\n🔍 Similar Food Items:")
    for i, result in enumerate(results, start=1):
        percentage_score = result["similarity_score"] * 100
        print(f"\n{i}  🍽️  {result['food_name']}")
        print(f"   📊 Match Score: {percentage_score:.1f}%")
        print(f"   🏷️  Cuisine: {result['cuisine_type']}")
        print(f"   🔥 Calories: {result['food_calories_per_serving']} per serving")
        print(f"   📝 Description: {result['food_description']}")

        if i < len(results):
            print("-" * 50)

    print("\n" + "=" * 50)


def peform_calorie_filtered_search(collection):
    print("\n🔥 Calorie-Filtered Search")
    print("-" * 50)

    query = input("Enter food name or description to search: ").strip()
    calorie_input = input(
        "Enter maximum calories per serving (or press Enter to skip): "
    ).strip()

    if not query:
        print("⚠️ Please enter a valid search query.")
        return

    max_calories = 0
    if calorie_input.isdigit():
        max_calories = int(calorie_input)

    print(f"\n🔍 Searching for '{query}' with max calories '{max_calories}'...")
    results = perform_filtered_similarity_search(
        collection=collection,
        query=query,
        cuisine_filter="",
        max_calories=max_calories,
        n_results=5,
    )

    for i, food in enumerate(results, start=1):
        percentage_score = food["similarity_score"] * 100
        print(f"\n{i}  🍽️  {food['food_name']}")
        print(f"   📊 Match Score: {percentage_score:.1f}%")
        print(f"   🏷️  Cuisine: {food['cuisine_type']}")
        print(f"   🔥 Calories: {food['food_calories_per_serving']} per serving")
        print(f"   📝 Description: {food['food_description']}")

        if i < len(results):
            print("-" * 50)

    print("\n" + "=" * 50)


def perform_cuisine_filtered_search(collection):
    print("\n🍣 Cuisine-Filtered Search")
    print("-" * 50)

    cuisines = [
        "Italian",
        "Thai",
        "Mexican",
        "Indian",
        "Japanese",
        "French",
        "Mediterranean",
        "American",
        "Health Food",
        "Dessert",
    ]
    print("Available Cuisines:")
    for i, cuisine in enumerate(cuisines, start=1):
        print(f"  {i}. {cuisine}")

    query = input("\nEnter food name or description to search: ").strip()
    choice = input("Select a cuisine by number (or press Enter to skip): ").strip()

    if not query:
        print("⚠️ Please enter a valid search query.")
        return

    cuisine_filter = ""
    if choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(cuisines):
            cuisine_filter = cuisines[idx]
    else:
        cuisine_filter = choice

    if not cuisine_filter:
        print("⚠️ No cuisine filter selected. Performing basic search instead.")
        return

    print(f"\n🔍 Searching for '{query}' with cuisine filter '{cuisine_filter}'...")
    results = perform_filtered_similarity_search(
        collection=collection,
        query=query,
        cuisine_filter=cuisine_filter,
        n_results=5,
    )

    for i, food in enumerate(results, start=1):
        percentage_score = food["similarity_score"] * 100
        print(f"\n{i}  🍽️  {food['food_name']}")
        print(f"   📊 Match Score: {percentage_score:.1f}%")
        print(f"   🏷️  Cuisine: {food['cuisine_type']}")
        print(f"   🔥 Calories: {food['food_calories_per_serving']} per serving")
        print(f"   📝 Description: {food['food_description']}")

        if i < len(results):
            print("-" * 50)

    print("\n" + "=" * 50)


def demontration_show():
    data = [
        {
            "query": "Spaghetti Carbonara",
            "cuisine_filter": "Italian",
            "max_calories": 600,
            "similarity_score": 0.92,
            "food_name": "Classic Spaghetti Carbonara",
            "cuisine_type": "Italian",
            "food_calories_per_serving": 580,
            "food_description": "A traditional Italian pasta dish made with eggs, cheese, pancetta, and pepper.",
        },
        {
            "query": "Chicken Tikka Masala",
            "cuisine_filter": "Indian",
            "max_calories": 700,
            "similarity_score": 0.89,
            "food_name": "Chicken Tikka Masala",
            "cuisine_type": "Indian",
            "food_calories_per_serving": 650,
            "food_description": "Grilled chicken pieces simmered in a creamy tomato sauce with spices.",
        },
    ]

    print("\n🚀 Demonstration Mode")
    print("-" * 50)
    for i, food in enumerate(data, start=1):
        percentage_score = food["similarity_score"] * 100
        print(f"\n{i}  🍽️  {food['food_name']}")
        print(f"   📊 Match Score: {percentage_score:.1f}%")
        print(f"   🏷️  Cuisine: {food['cuisine_type']}")
        print(f"   🔥 Calories: {food['food_calories_per_serving']} per serving")
        print(f"   📝 Description: {food['food_description']}")


def show_help_menu():
    print("\nHelp Menu:")
    print("  1. Basic similarity search: Find similar food items based on a query.")
    print("  2. Cuisine-filtered search: Filter results by specific cuisine type.")
    print(
        "  3. Calorie-filtered search: Filter results by maximum calories per serving."
    )
    print(
        "  4. Combined filters search: Use both cuisine and calorie filters together."
    )
    print("  5. Demonstration mode: View example searches with predefined data.")
    print("  6. Help: Show this help menu.")
    print("  7. Exit: Exit the advanced search system.")


def interactive_advanced_search(collection):
    """Interactive advanced search with filtering options"""
    print("\n" + "=" * 50)
    print("🔧 ADVANCED SEARCH WITH FILTERS")
    print("=" * 50)
    print("Search Options:")
    print("  1. Basic similarity search")
    print("  2. Cuisine-filtered search")
    print("  3. Calorie-filtered search")
    print("  4. Combined filters search")
    print("  5. Demonstration mode")
    print("  6. Help")
    print("  7. Exit")
    print("-" * 50)

    while True:
        try:
            choice = input("\n📋Select an option (1-7): ").strip()

            if choice == "1":
                perform_basic_search(collection)
            elif choice == "2":
                perform_cuisine_filtered_search(collection)
            elif choice == "3":
                peform_calorie_filtered_search(collection)
            elif choice == "4":
                perform_combined_filtered_search(collection)
            elif choice == "5":
                demontration_show()
            elif choice == "6":
                show_help_menu()
            elif choice == "7":
                print("👋 Exiting the Advanced Search System. Goodbye!")
                break
        except KeyboardInterrupt:
            print("\n👋 Exiting the Advanced Search System. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error during search: {e}")


if __name__ == "__main__":
    main()
