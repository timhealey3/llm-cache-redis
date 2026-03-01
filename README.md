# LLM Cache Redis

A professional Flask application for vector-based caching of LLM responses using Redis.

## Features
- **Vector-Based Cache:** Uses Redis vector similarity search for fuzzy cache lookups.
- **Service Layer Architecture:** Separation of business logic from API routes.
- **Config Management:** Centralized configuration (`src/llm_cache/config.py`).
- **Scalable Structure:** Follows standard Flask project layout (`src/` directory, factories).

## Setup

1. **Prerequisites:**
   - Python 3.12+
   - Redis Stack (required for vector search features)

2. **Environment Variables:**
   - Copy `.env.example` to `.env`.
   - Update `REDIS_HOST` and other variables as needed.

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize Redis Index:**
   ```bash
   python manage.py init-index
   ```

5. **Run Application:**
   ```bash
   python run.py
   ```

## Directory Structure
```
llm-cache-redis/
├── src/
│   └── llm_cache/
│       ├── __init__.py     # Application factory
│       ├── api/            # API blueprints and routes
│       ├── core/           # Core logic (Redis, vector search)
│       └── config.py       # Configuration management
├── tests/                  # Test suite
├── run.py                  # Dev runner
├── manage.py               # CLI tool (init-index)
└── requirements.txt        # Dependencies
```
