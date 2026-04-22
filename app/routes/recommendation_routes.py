from flask import Blueprint, request, jsonify
from app.services.recommendation_service import (
    create_recommendations,
    get_all_recommendations
)

recommendation_bp = Blueprint("recommendation", __name__)

@recommendation_bp.route("/", methods=["GET"])
def index():
    return "API Rekomendasi Jam telah berjalan!"
    

@recommendation_bp.route("/recommendations/generate", methods=["POST"])
def generate():
    data = request.get_json()
    theme = data.get("theme")
    total = data.get("total")

    if not theme:
        return jsonify({"error": "Theme is required"}), 400
    
    if not total:
        return jsonify({"error": "Total is required"}), 400
    
    if total <= 0:
        return jsonify({"error": "Total harus besar dari 0"}), 400
    
    if total > 10:
        return jsonify({"error": "Total maksimal harus 10"}), 400

    try:
        result = create_recommendations(theme, total)

        return jsonify({
            "theme": theme,
            "total": len(result),
            "data": result
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@recommendation_bp.route("/recommendations", methods=["GET"])
def get_all():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)

    data = get_all_recommendations(page=page, per_page=per_page)

    return jsonify(data)