from module.collection import create_collection
from module.load_data import load_data
from module.similarity import (
    populate_similarity_collection,
    perform_similarity_search,
)

food_items = []


def suggested_related_search_queries(result):
    if not result:
        return

    cuisine = list(set([r["cuisine_type"] for r in result]))

    for cuisine in cuisine[:3]:
        print(f"   • Explore more {cuisine} cuisine dishes!")

    avg_calories = sum(r["food_calories_per_serving"] for r in result) / len(result)
    if avg_calories < 350:
        print("   • Looking for low-calorie meal options?")
    elif avg_calories > 700:
        print("   • Interested in hearty and filling meals?")


def show_help_menu():
    """Display help information for users"""
    print("\n📖 HELP MENU")
    print("-" * 30)
    print("Search Examples:")
    print("  • 'chocolate dessert' - Find chocolate desserts")
    print("  • 'Italian food' - Find Italian cuisine")
    print("  • 'sweet treats' - Find sweet desserts")
    print("  • 'baked goods' - Find baked items")
    print("  • 'low calorie' - Find lower-calorie options")
    print("\nCommands:")
    print("  • 'help' - Show this help menu")
    print("  • 'quit' - Exit the system")


def handle_food_search(collection, query):
    print(f"\n🔍 Searching for '{query}'...")
    print("   Please wait...")

    results = perform_similarity_search(collection, query, n_results=5)

    if not results:
        print("⚠️ No similar food items found.")
        return

    print(f"✅ Found {len(results)} recommended items:")
    print("-" * 50)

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


def interactive_food_chatbot(collection):
    print("\n" + "=" * 50)
    print("🤖 Welcome to the Food Recommendation Chatbot!")
    print("=" * 50)
    print("Commands:")
    print("  • Type any food name or description to search")
    print("  • 'help' - Show available commands")
    print("  • 'quit' or 'exit' - Exit the system")
    print("  • Ctrl+C - Emergency exit")
    print("-" * 50)

    while True:
        try:
            user_input = input("\n🔍 Search for food: ").strip()

            if not user_input:
                print("⚠️ Please enter a valid input.")
                continue

            if user_input.lower() in ["quit", "exit", "q"]:
                print("👋 Exiting the Food Recommendation System. Goodbye!")
                break
            elif user_input.lower() in ["help", "h"]:
                show_help_menu()
                continue
            else:
                handle_food_search(collection, user_input)

        except KeyboardInterrupt:
            print("\n👋 Exiting the Food Recommendation System. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error processing request: {e}")


def main():
    try:
        print("🍽️ Interactive Food Recommendation System...")
        print("=" * 50)
        print("Loading food data...")

        global food_items
        food_items = load_data("data/food_data.json")
        print(f"✅ Loaded {len(food_items)} food items.")

        collection_name = "food_recommendation_collection"
        collection = create_collection(
            collection_name=collection_name,
            collection_metadata={"description": "Food recommendation collection"},
        )

        populate_similarity_collection(collection, food_items)
        print(f"✅ Populated collection '{collection_name}' with food items.")

        interactive_food_chatbot(collection)
    except Exception as e:
        print(f"❌ Error initializing system: {e}")


if __name__ == "__main__":
    main()
