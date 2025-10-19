# 🍽️ Enhanced RAG Food Recommendation System

An interactive AI-powered food recommendation and search toolkit that combines:

- **Vector similarity search** using ChromaDB + SentenceTransformer embeddings (`all-MiniLM-L6-v2`)
- **Retrieval-Augmented Generation (RAG)** for contextual LLM responses via OpenRouter (IBM Granite model or any configured model)
- **Multiple interaction modes**: basic chatbot, advanced filtered search, and enhanced LLM-driven comparison.

This repository demonstrates how to load a structured food dataset, build a semantic vector collection, perform similarity and filtered searches, and enhance results with contextual LLM responses.

---

## 📁 Repository Structure

```
food_recommend/
│
├── enhanced_rag.py                # Main enhanced RAG chatbot with LLM reasoning & comparison
├── interactive_search.py          # Basic similarity-based interactive chatbot
├── advanced_search.py             # Advanced search with cuisine & calorie filters
├── config.py                      # Centralized settings (model name, API key, base URL)
├── requirements.txt               # Python dependencies
├── data/
│   └── food_data.json             # Source food dataset (JSON records)
└── module/
    ├── collection.py              # Create ChromaDB collection + embedding function
    ├── load_data.py               # Load & normalize food dataset
    ├── similarity.py              # Populate collection + perform similarity & filtered searches
    ├── context_llm.py             # Build textual context blocks for LLM prompts
    ├── llm.py                     # OpenRouter LLM factory (wraps llama-index OpenRouter client)
    └── __init__.py
```

---

## 🧠 High-Level Architecture & Flow

<p align="center">
    <img src="img/architecture.png" alt="Enhanced RAG Food Recommendation Flow Diagram" width="820" />
</p>

### Data Lifecycle

1. **Load**: `load_data.py` reads `data/food_data.json`, adds missing fields (`food_id`, `taste_profile`, etc.).
2. **Embed**: `collection.py` creates a new Chroma collection with a sentence-transformer embedding function.
3. **Populate**: `similarity.py` builds rich natural-language documents from food metadata and stores them.
4. **Retrieve**: Similarity search (`perform_similarity_search`) and filtered search (`perform_filtered_similarity_search`).
5. **Augment**: `context_llm.py` formats top-N results into a structured context block.
6. **Generate**: `enhanced_rag.py` prompts an LLM for recommendation or comparison responses.

### Interaction Modes

| Script                  | Mode         | Capabilities                                                       |
| ----------------------- | ------------ | ------------------------------------------------------------------ |
| `interactive_search.py` | Basic        | Free-form similarity search + formatted results                    |
| `advanced_search.py`    | Advanced     | Adds cuisine + calorie + combined filters & demo mode              |
| `enhanced_rag.py`       | Enhanced RAG | LLM-backed recommendations + query comparison + fallback responses |

---

## 🔍 Core Components Explained

### Embedding & Collection (`module/collection.py`)

Creates a fresh Chroma collection each run, deleting any existing with the same name. Embeddings: `all-MiniLM-L6-v2`.

### Document Construction (`populate_similarity_collection`)

Concatenates fields: name, description, ingredients, cuisine, cooking method, taste profile, health benefits, nutritional factors → stored as searchable text + metadata for filtering.

### Retrieval Functions (`module/similarity.py`)

- `perform_similarity_search(query, n_results)` – pure semantic search.
- `perform_filtered_similarity_search(query, cuisine_filter, max_calories, n_results)` – builds a `where` clause with `$and` filters for metadata.

### Context Assembly (`module/context_llm.py`)

Turns retrieved results into a structured multi-line block the LLM can reason over (options, descriptions, calories, ingredients, similarity percentages).

### LLM Invocation (`module/llm.py` + `enhanced_rag.py`)

Uses `OpenRouter` via `llama_index.llms.openrouter.OpenRouter` with model/API credentials from `.env`/environment through `config.py`.

### Fallback Logic

If LLM call fails, `enhanced_rag.py` produces a deterministic recommendation (`generate_fallback_response` / `generate_simple_comparison`).

---

## 📦 Installation

### 1. Clone & Enter

```bash
git clone <your-repo-url>
cd food_recommend
```

### 2. Create Virtual Environment (recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file (or export environment variables) with:

```
MODEL_NAME=ibm-granite-13b-instruct    # or another OpenRouter-supported model
MODEL_API_KEY=sk-your-openrouter-key
MODEL_BASE_URL=https://openrouter.ai/api/v1
```

Adjust model base URL and name for your provider (the defaults in `config.py` are placeholders).

---

## 🗃️ Data Format (`food_data.json` expectations)

Each item may include:

```json
{
  "food_name": "Grilled Salmon",
  "food_description": "Fresh salmon fillet grilled with herbs",
  "food_ingredients": ["Salmon", "Olive Oil", "Lemon", "Herbs"],
  "cuisine_type": "Mediterranean",
  "food_calories_per_serving": 420,
  "cooking_method": "Grilling",
  "food_health_benefits": "Omega-3 rich, heart healthy",
  "food_features": { "taste": "savory", "texture": "tender" },
  "food_nutritional_factors": { "protein": "High", "fat": "Moderate" }
}
```

Missing fields are auto-filled with defaults; derived fields:

- `taste_profile` ← joined non-empty values from `food_features`
- `food_nutritional_factors` ← flattened to comma string

---

## 🚀 Usage

### Option A: Basic Chatbot

```bash
python interactive_search.py
```

Example prompt: `spicy chicken` → returns top matches.

### Option B: Advanced Filtered Search

```bash
python advanced_search.py
```

Choose options (1–7) for basic, cuisine, calorie, combined filters, demo, help, exit.

### Option C: Enhanced RAG Chatbot with LLM

```bash
python enhanced_rag.py
```

Supported commands:

- Natural language queries: `I'm craving a light, high-protein lunch`
- `help` – show menu
- `compare` – enter two queries for side-by-side LLM reasoning
- `quit` / `exit` – terminate

### Sample Comparison Flow

1. Run `python enhanced_rag.py`
2. Type `compare`
3. Enter: `spicy vegetarian dinner` and `low-carb Italian lunch`
4. LLM returns comparison + table of top results.

---

## 🧪 Quick Test Script (Optional)

Create `smoke_test.py` to validate pipeline:

```python
from module.load_data import load_data
from module.collection import create_collection
from module.similarity import populate_similarity_collection, perform_similarity_search

items = load_data("data/food_data.json")
col = create_collection("smoke_test", {"description": "test"})
populate_similarity_collection(col, items)
print(perform_similarity_search(col, "italian pasta", 3))
```

Run:

```bash
python smoke_test.py
```

---

## ⚙️ Configuration Details

`config.py` uses `pydantic-settings` + `dotenv` allowing environment overrides. Runtime model params (temperature, max_tokens) passed when instantiating `openapi_llm()` in scripts.

---

## 🛡️ Error Handling & Resilience

- Collection recreation ensures a clean slate per run.
- LLM failures trigger fallback textual responses.
- Empty query checks and user input validation in CLI loops.
- Filter construction safely builds `$and` only when needed.

---

## 📈 Extensibility Ideas

- Add nutrition-based filtering (protein > X, carbs < Y) using metadata expansion.
- Persist ChromaDB to disk (currently ephemeral client) for faster warm starts.
- Integrate streaming LLM responses for better UX.
- Add a FastAPI REST layer exposing search & recommend endpoints.
- Introduce user preference profiles and re-rank results.
- Support multi-vector embedding (taste vs health) and weighted fusion.
- Add tests (pytest) for: data loading normalization, search edge cases, fallback logic.
- Implement caching of popular queries.

---

## 🧪 Suggested Test Cases (Future)

- `test_load_data_missing_fields()` ensures defaults applied.
- `test_similarity_search_no_results()` returns empty list gracefully.
- `test_filtered_search_combined()` verifies `$and` filter logic.
- `test_context_builder_structure()` validates presence of required lines.
- Mocked LLM call to test fallback path.

---

## 🔐 Security Notes

- Do not hardcode real API keys; use `.env`.
- Consider rate limiting or API error backoff for production usage.

---

## 🗺️ Roadmap

- Web UI (React + FastAPI backend)
- User session memory for multi-turn personalized recommendations
- Nutrition goal planning (weekly meal suggestions)
- Image-to-food query via multimodal embeddings

---

## 🙌 Acknowledgments

- [ChromaDB](https://www.trychroma.com/) for vector database
- [Sentence Transformers](https://www.sbert.net/) for embeddings
- [LlamaIndex](https://www.llamaindex.ai/) + OpenRouter for LLM abstraction

---

## 📄 License

Add a license of your choice (e.g., MIT) – currently unspecified.

---

## 💬 Support

Open issues or suggest enhancements. Contributions are welcome!
