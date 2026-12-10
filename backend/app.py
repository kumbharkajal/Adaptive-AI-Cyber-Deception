
from flask import Flask, jsonify

from routes.health import health_bp
from routes.analysis import analysis_bp


def create_app():

    app = Flask(__name__)

    # Register API routes
    app.register_blueprint(health_bp)
    app.register_blueprint(analysis_bp)

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "project": "Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence",
            "message": "Backend API is running",
            "status": "success"
        }), 200

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "status": "error",
            "message": "Endpoint not found"
        }), 404

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="127.0.0.1", port=5000, debug=True)
