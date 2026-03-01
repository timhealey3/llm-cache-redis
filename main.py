import json
import time
import redis
from redis.commands.search.field import (
        NumericField,
        TagField,
        TextField,
        VectorField
)
from redis.commands.search.index_definition import IndexDefinition, IndexType
from redis.commands.search.query import Query
from sentence_transformers import SentenceTransformer
from flask import Flask, request
import random
import numpy as np
import uuid

app = Flask(__name__)
embedder = SentenceTransformer('msmarco-distilbert-base-v4')

@app.route('/', methods=["GET"])
def llm_cache():
    print(llm_cache)
    # Use MS Marco for embeddings
    global embedder
    unique_id = str(uuid.uuid4())
    client = redis.Redis(host="localhost", port=6379, decode_responses=True)
    messages = {"prompt": "some prompt here", "response": "some response here", "model": "gemmai-v2", "createdAt": "2026-02-28t20:2520.356101855Z"}
    pipeline = client.pipeline()
    embeddedMessage = embedder.encode(messages["prompt"]).astype(np.float32).tolist()
    messages["prompt"] = embeddedMessage
    
    redis_key = "llm-cache:{unique_id}"
    client.json().set(redis_key, "$", messages)

    return "return something"

if __name__ == '__main__':
    app.run(debug=True)
