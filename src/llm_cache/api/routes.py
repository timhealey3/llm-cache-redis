from flask import Blueprint, request, jsonify, current_app
from src.llm_cache.core.vector_service import get_vector_service

api_bp = Blueprint('api', __name__)

@api_bp.route('/result_exist', methods=["GET"])
def llm_cache():
    """Endpoint for checking the LLM cache and storing new responses."""
    vector_service = get_vector_service()

    data = request.json
    if not data:
        return jsonify({"error": "No JSON body provided"}), 400

    prompt = data.get("prompt")

    embedded_prompt = vector_service.encode_prompt(prompt)
    
    # Check if prompt vector exists in Redis
    cached_result = vector_service.check_if_exists(
        embedded_prompt,
        threshold=current_app.config['CACHE_THRESHOLD']
    )
    
    if cached_result:
        return jsonify({"status": "cached", "response": cached_result})
    else:
        return jsonify({"status": "miss"})

@api_bp.route('/add_result', methods=["PUT"])
def add_result():
    vector_service = get_vector_service()
    data = request.json
    if not data:
        return jsonify({"error": "No JSON body provided"}), 400

    prompt = data.get("prompt")
    response = data.get("response")
    model = data.get("model")

    if not all([prompt, response, model]):
        return jsonify({"error": "prompt, response, and model are all required"}), 400

    try:
        embedded_prompt = vector_service.encode_prompt(prompt)
        vector_service.cache_response(
            prompt,
            response,
            model,
            embedded_prompt
        )
        return jsonify({"message": "added to cache"}), 200
    except Exception as e:
        return jsonify({"error": "there was a problem adding to the cache"}), 500