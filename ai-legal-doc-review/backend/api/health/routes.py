"""
backend/api/health/routes.py
Health-check namespace
"""
from flask_restx import Namespace, Resource
from config.settings import settings

ns = Namespace("health", description="API health check")


@ns.route("/")
class HealthCheck(Resource):
    def get(self):
        """Returns API health status."""
        return {
            "status": "healthy",
            "version": "1.0.0",
            "service": "AI Legal Document Review API",
            "llm_provider": settings.LLM_PROVIDER,
        }, 200


@ns.route("/ping")
class Ping(Resource):
    def get(self):
        return {"message": "pong"}, 200
