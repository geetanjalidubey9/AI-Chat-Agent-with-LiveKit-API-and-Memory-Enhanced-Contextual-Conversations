from flask import jsonify, current_app, request
from livekit import api
from livekit import rtc
import threading
import uuid
import os
from .liveKit_Connection import run_ai_background
from db import collection
from datetime import datetime, timedelta, timezone

class TokenGenerator:
    def __init__(self, api_key=None, api_secret=None):
        self.api_key = api_key or os.getenv("LIVEKIT_API_KEY")
        self.api_secret = api_secret or os.getenv("LIVEKIT_API_SECRET")

    def generate(self, room: str, identity: str) -> str:
     token = api.AccessToken(
        os.getenv('LIVEKIT_API_KEY'),
        os.getenv('LIVEKIT_API_SECRET')
    ).with_identity(identity).with_name(identity).with_grants(
        api.VideoGrants(
            room=room,
            room_join=True,
            can_publish=True,
            can_subscribe=True
        )
    ).to_jwt()
     return token

class LivekitRepository:
    def __init__(self, collection):
        self.collection = collection

    def get(self, human_identity: str):
        try:
            result = self.collection.query(
                where={"human_identity": human_identity},
                include=["metadatas"],
                n_results=1
            )
            if result['metadatas']:
                return result['metadatas'][0]
        except Exception:
            return None

    def save(self, human_identity: str, human_token: str, ai_token: str, chat_room: str, expires_at: str):
        self.collection.upsert(
            documents=[human_identity],
            metadatas=[{
                "human_token": human_token,
                "ai_token": ai_token,
                "chat_room": chat_room,
                "expires_at": expires_at
            }],
            ids=[human_identity]
        )

def is_token_valid(token_info):
    if not token_info or "expires_at" not in token_info:
        return False
    expires_at = datetime.fromisoformat(token_info["expires_at"])
    return datetime.now(timezone.utc) < expires_at

def set_tokens():
    try:
        data = request.json or {}
        human_identity = data.get("human_identity") or f"user-{uuid.uuid4().hex[:8]}"
        token_repo = LivekitRepository(collection)
        token_generator = TokenGenerator()
        token_info = token_repo.get(human_identity)
        if not token_info or not is_token_valid(token_info):
            chat_room = f"chat-{uuid.uuid4()}"
            ai_identity = "chatbot"

            human_token = token_generator.generate(chat_room, human_identity)
            ai_token = token_generator.generate(chat_room, ai_identity)
            expires_at = (datetime.now(timezone.utc) + timedelta(hours=24)).isoformat()

            token_repo.save(human_identity, human_token, ai_token, chat_room, expires_at)
            threading.Thread(
                target=run_ai_background, args=(chat_room, ai_token), daemon=True
            ).start()
        else:
            human_token = token_info["human_token"]
            ai_token = token_info["ai_token"]
            chat_room = token_info["chat_room"]
            ai_identity = "chatbot"
        return jsonify({
            "success": True,
            "room": chat_room,
            "human": {"identity": human_identity, "token": human_token},
            "ai": {"identity": ai_identity, "token": ai_token}
        }), 200
    except Exception as e:
        current_app.logger.error(f"Error generating tokens: {e}")
        return jsonify({
            "success": False,
            "error": "Failed to generate tokens",
            "details": str(e)
        }), 500



