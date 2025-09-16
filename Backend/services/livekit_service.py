from flask import request, jsonify,current_app
import jwt
import time
import os
import uuid
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
def generate_token(room: str) -> str:
    try:
        identity = "chatbot" 

        payload = {
            "iss": LIVEKIT_API_KEY,
            "exp": int(time.time()) + 3600, 
            "room": room,
            "identity": identity,
            "grant": {
                "roomJoin": True,
                "canPublish": True,
                "canSubscribe": True,
                "type": "chat"
            }
        }

        token = jwt.encode(payload, LIVEKIT_API_SECRET, algorithm="HS256")
        return token
    except Exception as e:
        current_app.logger.error(f"Error generating token: {e}")
        raise

def get_token():
    try:
        room = f"chat-{uuid.uuid4()}" 
        token = generate_token(room)
        return jsonify({
            "success": True,
            "token": token,
            "room": room,
            "identity": "chatbot"
        }), 200
    except Exception as e:
        current_app.logger.error(f"Error in get_token endpoint: {e}")
        return jsonify({
            "success": False,
            "error": "Failed to generate token",
            "details": str(e)
 }), 500
