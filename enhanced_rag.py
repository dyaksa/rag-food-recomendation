from module.llm import openapi_llm
from module.load_data import load_data
from module.collection import create_collection
from module.similarity import populate_similarity_collection, perform_similarity_search
from module.context_llm import prepare_context_for_llm
from llama_index.core.llms import ChatMessage
from module.llm import openapi_llm
from typing import List, Dict


def generate_llm_comparison_response(
    query1: str, query2: str, results1: List[Dict], results2: List[Dict]
) -> str:
    try:
        context1 = prepare_context_for_llm(query=query1, items=results1)
        context2 = prepare_context_for_llm(query=query2, items=results2)

        messages = [
            ChatMessage(
                role="system",
                content="""You are analyzing and comparing two different food preference queries. Please provide a thoughtful comparison.
                """,
            ),
            ChatMessage(
                role="user",
                content=f"""
                    Query 1: "{query1}"
                    Top Results for Query 1:
                    {context1}
                    Query 2: "{query2}"
                    Top Results for Query 2:
                    {context2}
                """,
            ),
            ChatMessage(
                role="assistant",
                content="""
                Please provide a short comparison that:
                1. Highlights the key differences between these two food preferences
                2. Notes any similarities or overlaps
                3. Explains which query might be better for different situations
                4. Recommends the best option from each query
                5. Keeps the analysis concise but insightful
                Comparison:""",
            ),
        ]

        llm = openapi_llm(
            temperature=0.2,
            max_tokens=800,
            max_retries=3,
        )
        generated_response = llm.chat(messages=messages)
        return str(generated_response)
    except Exception as e:
        return generate_simple_comparison(query1, query2, results1, results2)


def generate_simple_comparison(
    query1: str, query2: str, results1: List[Dict], results2: List[Dict]
) -> str:
    """Simple comparison fallback"""
    if not results1 and not results2:
        return "No results found for either query."
    if not results1:
        return f"Found results for '{query2}' but none for '{query1}'."
    if not results2:
        return f"Found results for '{query1}' but none for '{query2}'."

    return f"For '{query1}', I recommend {results1[0]['food_name']}. For '{query2}', {results2[0]['food_name']} would be perfect."


def generate_llm_reg_response(query: str, search_results: List[Dict]) -> str:
    try:
        context = prepare_context_for_llm(query=query, items=search_results)

        messages = [
            ChatMessage(
                role="system",
                content="""
                You are a helpful food recommendation assistant. A user is asking for food recommendations, and I've retrieved relevant options from a food database.
                """,
            ),
            ChatMessage(
                role="user",
                content=f"""
                User Query: {query}

                Context:
                {context}

                Based on the above context, please provide a concise and informative response to the user's query, recommending food options as appropriate.
                """,
            ),
            ChatMessage(
                role="assistant",
                content="""
                Please provide a helpful, short response that:
                1. Acknowledges the user's request
                2. Recommends 2-3 specific food items from the retrieved options
                3. Explains why these recommendations match their request
                4. Includes relevant details like cuisine type, calories, or health benefits
                5. Uses a friendly, conversational tone
                6. Keeps the response concise but informative
                """,
            ),
        ]

        llm = openapi_llm(
            temperature=0.1,
            max_tokens=1000,
            max_retries=3,
        )
        generated_response = llm.chat(messages=messages)
        return str(generated_response)
    except Exception as e:
        print(f"Error generating LLM response: {e}")
        return generate_fallback_response(query, search_results)


def generate_fallback_response(query: str, search_results: List[Dict]) -> str:
    """Generate fallback response when LLM fails"""
    if not search_results:
        return "I couldn't find any food items matching your request. Try describing what you're in the mood for with different words!"

    top_result = search_results[0]
    response_parts = []

    response_parts.append(
        f"Based on your request for '{query}', I'd recommend {top_result['food_name']}."
    )
    response_parts.append(
        f"It's a {top_result['cuisine_type']} dish with {top_result['food_calories_per_serving']} calories per serving."
    )

    if len(search_results) > 1:
        second_choice = search_results[1]
        response_parts.append(
            f"Another great option would be {second_choice['food_name']}."
        )

    return " ".join(response_parts)


def handle_enhanced_rag_query(collection, query: str, conversation_history: List[str]):
    print(f"\n🔍 Searching vector database for: '{query}'...")

    search_results = perform_similarity_search(collection, query, n_results=5)

    if not search_results:
        print("⚠️ No similar food items found.")
        return

    print(f"✅ Found {len(search_results)} relevant items. Generating response...")
    print("🧠 Generating AI-powered response...")

    ai_response = generate_llm_reg_response(query, search_results)
    print("\n🤖 Enhanced RAG Chatbot Response:")
    print(ai_response)

    print(f"\n📊 Search Results Details:")
    print("-" * 45)

    for i, item in enumerate(search_results, start=1):
        print(f"\n{i}  🍽️  {item['food_name']}")
        print(
            f"   📍 {item['cuisine_type']} | 🔥 {item['food_calories_per_serving']} cal | 📈 {item['similarity_score']*100:.1f}% match"
        )
        if i < 3:
            print()


def handle_comparison_query(collection):
    """Enhanced comparison between two food queries using LLM"""
    print("\n🔄 ENHANCED COMPARISON MODE")
    print("   Powered by AI Analysis")
    print("-" * 35)

    query1 = input("Enter first food query: ").strip()
    query2 = input("Enter second food query: ").strip()

    if not query1 or not query2:
        print("⚠️ Both queries must be provided.")
        return

    results1 = perform_similarity_search(collection, query1, n_results=5)
    results2 = perform_similarity_search(collection, query2, n_results=5)

    compare_response = generate_llm_comparison_response(
        query1=query1, query2=query2, results1=results1, results2=results2
    )

    print("\n🤖 Enhanced Comparison Response:")
    print(compare_response)

    print(f"\n📊 DETAILED COMPARISON")
    print("=" * 60)
    print(
        f"{'Query 1: ' + query1[:20] + '...' if len(query1) > 20 else 'Query 1: ' + query1:<30} | {'Query 2: ' + query2[:20] + '...' if len(query2) > 20 else 'Query 2: ' + query2}"
    )
    print("-" * 60)

    max_results = max(len(results1), len(results2))
    for i in range(min(max_results, 3)):
        left = (
            f"{results1[i]['food_name']} ({results1[i]['similarity_score']*100:.0f}%)"
            if i < len(results1)
            else "---"
        )
        right = (
            f"{results2[i]['food_name']} ({results2[i]['similarity_score']*100:.0f}%)"
            if i < len(results2)
            else "---"
        )
        print(f"{left[:30]:<30} | {right[:30]}")


def enhanced_rag_food_chatbot(collection):
    """Enhanced RAG-powered conversational food chatbot with IBM Granite"""
    print("\n" + "=" * 70)
    print("🤖 ENHANCED RAG FOOD RECOMMENDATION CHATBOT")
    print("   Powered by IBM's Granite Model")
    print("=" * 70)
    print("💬 Ask me about food recommendations using natural language!")
    print("\nExample queries:")
    print("  • 'I want something spicy and healthy for dinner'")
    print("  • 'What Italian dishes do you recommend under 400 calories?'")
    print("  • 'I'm craving comfort food for a cold evening'")
    print("  • 'Suggest some protein-rich breakfast options'")
    print("\nCommands:")
    print("  • 'help' - Show detailed help menu")
    print("  • 'compare' - Compare recommendations for two different queries")
    print("  • 'quit' - Exit the chatbot")
    print("-" * 70)

    conversation_history = []

    while True:
        try:
            user_input = input("\n👤 You: ").strip()

            if user_input.lower() in ["quit", "exit", "q"]:
                print("👋 Exiting the Enhanced RAG Food Chatbot. Goodbye!")
                break

            elif user_input.lower() in ["help", "h"]:
                print("\n📋 Help Menu:")
                print("  • Type any food-related query to get recommendations.")
                print("  • Use natural language to describe your preferences.")
                print("  • Type 'compare' to compare recommendations for two queries.")
                print("  • Type 'quit' or 'exit' to leave the chatbot.")
                continue
            elif user_input.lower() == "compare":
                handle_comparison_query(collection)
            else:
                handle_enhanced_rag_query(collection, user_input, conversation_history)
                conversation_history.append(user_input)

                if len(conversation_history) > 3:
                    conversation_history = conversation_history[-3:]

        except KeyboardInterrupt:
            print("\n👋 Exiting the Enhanced RAG Food Chatbot. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error processing request: {e}")


def main():
    try:
        print("🤖 Enhanced RAG-Powered Food Recommendation Chatbot")
        print("   Powered by IBM Granite & ChromaDB")
        print("=" * 55)

        global food_items
        food_items = load_data("data/food_data.json")

        collection_name = "enhanced_food_recommendation_collection"
        collection = create_collection(
            collection_name=collection_name,
            collection_metadata={
                "description": "Enhanced Food recommendation collection"
            },
        )

        populate_similarity_collection(collection, food_items)
        print(f"✅ Collection '{collection_name}' is ready with food items.")

        print("🔗 Testing LLM connection...")
        test_response = openapi_llm().complete("Hello, how are you?")
        if test_response:
            print(f"✅ LLM is working: {test_response}")
        else:
            print("❌ LLM is not responding.")
            return

        enhanced_rag_food_chatbot(collection)

    except Exception as e:
        print(f"❌ Error initializing LLM: {e}")


if __name__ == "__main__":
    main()
