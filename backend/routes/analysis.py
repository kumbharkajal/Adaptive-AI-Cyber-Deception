from flask import Blueprint, jsonify, request
from elasticsearch import Elasticsearch, ApiError, TransportError
from elasticsearch import Elasticsearch
from elasticsearch import ApiError, TransportError

analysis_bp = Blueprint("analysis", __name__)

# Connect Flask to Elasticsearch
es = Elasticsearch("http://localhost:9200")

INDEX_NAME = "cyber-threat-events"


@analysis_bp.route("/api/analyze", methods=["POST"])
def analyze_event():

    if not request.is_json:
        return jsonify({
            "status": "error",
            "message": "Request must contain JSON data"
        }), 415

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Invalid JSON object"
        }), 400

    event_id = data.get("event_id")
    session_id = data.get("session_id")
    category = data.get("category")
    score = data.get("score")
    reason = data.get("reason")
    timestamp = data.get("timestamp")

    if not any(
        isinstance(value, str) and value.strip()
        for value in (event_id, session_id)
    ):
        return jsonify({
            "status": "error",
            "message": "event_id or session_id is required"
        }), 400

    if not isinstance(category, str) or not category.strip():
        return jsonify({
            "status": "error",
            "message": "Valid category is required"
        }), 400

    if (
        isinstance(score, bool)
        or not isinstance(score, (int, float))
        or not 0 <= score <= 100
    ):
        return jsonify({
            "status": "error",
            "message": "Score must be between 0 and 100"
        }), 400

    if not isinstance(reason, str) or not reason.strip():
        return jsonify({
            "status": "error",
            "message": "Valid reason is required"
        }), 400

    if not isinstance(timestamp, str) or not timestamp.strip():
        return jsonify({
            "status": "error",
            "message": "Timestamp is required"
        }), 400

    event = {
        "event_id": event_id,
        "session_id": session_id,
        "category": category.strip(),
        "score": score,
        "reason": reason.strip(),
        "timestamp": timestamp
    }

    try:
        if not es.ping():
            return jsonify({
                "status": "error",
                "message": "Elasticsearch is unavailable"
            }), 503

        result = es.index(
            index=INDEX_NAME,
            document=event
        )

        return jsonify({
            "status": "success",
            "message": "Threat event stored in Elasticsearch",
            "document_id": result["_id"],
            "data": event
        }), 201

    except (ApiError, TransportError, OSError) as error:
        return jsonify({
            "status": "error",
            "message": "Failed to store event",
            "details": str(error)
        }), 500


@analysis_bp.route("/api/events", methods=["GET"])
def get_events():

    try:
        result = es.search(
            index=INDEX_NAME,
            query={"match_all": {}},
            size=100
        )

        events = [
            hit["_source"]
            for hit in result["hits"]["hits"]
        ]

        return jsonify({
            "status": "success",
            "total_events": len(events),
            "events": events
        }), 200

    except (ApiError, TransportError, OSError) as error:
        return jsonify({
            "status": "error",
            "message": "Could not retrieve events",
            "details": str(error)
        }), 500
