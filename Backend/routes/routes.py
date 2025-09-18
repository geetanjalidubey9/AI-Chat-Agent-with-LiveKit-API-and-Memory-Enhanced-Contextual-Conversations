from flask import Blueprint
from services.livekit_service import set_tokens
from services.liveKit_Connection import get_ai_response_view
token_gen = Blueprint("token_gen", __name__)
token_gen.add_url_rule("/set-token", view_func=set_tokens, methods=["POST"])
token_gen.add_url_rule("/ai-response", view_func=get_ai_response_view, methods=["POST"])