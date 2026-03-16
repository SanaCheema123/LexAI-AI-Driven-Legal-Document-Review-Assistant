"""
backend/__init__.py
Flask application factory
"""
import logging
from flask import Flask
from flask_restx import Api
from flask_cors import CORS

from config.settings import settings


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = settings.SECRET_KEY
    app.config["MAX_CONTENT_LENGTH"] = settings.MAX_CONTENT_LENGTH
    app.config["UPLOAD_FOLDER"] = str(settings.UPLOAD_FOLDER)

    # CORS
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Logging
    logging.basicConfig(
        level=getattr(logging, settings.LOG_LEVEL),
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    # Flask-RESTX API
    api = Api(
        app,
        version="1.0",
        title="AI Legal Document Review API",
        description="REST API for AI-driven legal document analysis",
        prefix="/api/v1",
        doc="/docs",
    )

    # Register namespaces
    from backend.api.documents.routes import ns as documents_ns
    from backend.api.review.routes import ns as review_ns
    from backend.api.health.routes import ns as health_ns

    api.add_namespace(health_ns, path="/health")
    api.add_namespace(documents_ns, path="/documents")
    api.add_namespace(review_ns, path="/review")

    return app
