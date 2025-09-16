from flask import Blueprint
from services.livekit_service import get_token

token_gen = Blueprint("token_gen", __name__)

# Register route with Blueprint
token_gen.add_url_rule("/get-token", view_func=get_token, methods=["GET"])
