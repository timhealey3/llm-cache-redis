import redis
import numpy as np
import uuid
from sentence_transformers import SentenceTransformer
from redis.commands.search.query import Query
from flask import current_app

class VectorCacheService:
    """Service for handling vector-based LLM caching in Redis."""
    
    def __init__(self, host='localhost', port=6379, password=None, model_name=None):
        """Initializes the vector cache service."""
        self.host = host
        self.port = port
        self.password = password
        self.model_name = model_name or 'msmarco-distilbert-base-v4'
        self._client = None
        self._embedder = None
    
    @property
    def client(self):
        """Lazy-loaded Redis client."""
        if self._client is None:
            self._client = redis.Redis(
                host=self.host,
                port=self.port,
                password=self.password,
                decode_responses=True
            )
        return self._client
    
    @property
    def embedder(self):
        """Lazy-loaded sentence-transformer model."""
        if self._embedder is None:
            self._embedder = SentenceTransformer(self.model_name)
        return self._embedder
    
    def check_if_exists(self, embedded_message, threshold=0.85):
        """Checks if a similar vector exists in the Redis vector index."""
        query = (
            Query('(*)=>[KNN 3 @vector $query_vector AS vector_score]')
            .sort_by('vector_score')
            .return_fields('vector_score', 'model', 'response', 'prompt')
            .dialect(2)
        )
        
        try:
            results = (
                self.client.ft('idx:llm_cache_vss')
                .search(
                    query,
                    {
                        'query_vector': np.array(embedded_message, dtype=np.float32).tobytes()
                    }
                ).docs
            )
        except Exception as e:
            print(f"Redis search error: {e}")
            return ""
        
        for result in results:
            # KNN distance score
            vector_score = round(1 - float(result.vector_score), 2)
            if vector_score > threshold:
                return result.response
        
        return ""
    
    def cache_response(self, prompt, response, model, embedded_prompt):
        """Caches an LLM response with its prompt vector in Redis."""
        unique_id = str(uuid.uuid4())
        data = {
            "prompt": prompt,
            "response": response,
            "model": model,
            "prompt_embeddings": embedded_prompt
        }
        
        redis_key = f"llm_cache:{unique_id}"
        self.client.json().set(redis_key, "$", data)
        return redis_key

    def encode_prompt(self, prompt):
        """Generates a vector embedding for the given prompt."""
        return self.embedder.encode(prompt).astype(np.float32).tolist()

# Singleton-like instance for the service (could also be initialized in create_app)
_vector_service = None

def get_vector_service():
    """Returns the global vector service instance initialized with current app config."""
    global _vector_service
    if _vector_service is None:
        _vector_service = VectorCacheService(
            host=current_app.config['REDIS_HOST'],
            port=current_app.config['REDIS_PORT'],
            password=current_app.config['REDIS_PASSWORD'],
            model_name=current_app.config['EMBEDDING_MODEL']
        )
    return _vector_service
