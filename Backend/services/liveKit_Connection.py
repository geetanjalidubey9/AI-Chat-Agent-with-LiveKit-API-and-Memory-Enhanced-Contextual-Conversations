from livekit import rtc
from db import collection  # your ChromaDB collection
import asyncio
import os
import uuid
from flask import request, jsonify
from datetime import datetime, timezone
import requests

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
LIVEKIT_URL = os.getenv("LIVEKIT_URL")

def get_ai_response_view():
    try:
        data = request.json
        messages = data.get("messages", [])  # list of messages from frontend
        ai_msg = get_ai_response(messages)    # call helper function
        return jsonify({"response": ai_msg})
    
    except Exception as e:
        return jsonify({"error": str(e), "response": "AI not available"}), 500
    
def get_ai_response(messages):
    try:
        payload_messages = [{"role": "user", "content": msg} for msg in messages]
        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = {"Authorization": f"Bearer {OPENROUTER_API_KEY}"}
        payload = {
            "model": "openai/gpt-oss-20b:free",
            "messages": payload_messages,
            "max_tokens": 200
        }
        resp = requests.post(url, json=payload, headers=headers)
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"[get_ai_response] Error: {e}")
        return "Sorry, AI is not available"

async def ai_connect(room_name: str, ai_token: str):
    room = rtc.Room()
    @room.on("participant_connected")
    def on_participant_connected(participant: rtc.RemoteParticipant):
        print(f"[Room {room_name}] Participant connected: {participant.identity}")

    # Event when message is received
    @room.on("data_received")
    def on_data_received(data: bytes, participant: rtc.RemoteParticipant):
        asyncio.create_task(handle_message(data, participant, room_name, room))

    async def handle_message(data, participant, room_name, room):
        try:
            user_msg = data.decode()
            print(f"[Room {room_name}] Message from {participant.identity}: {user_msg}")
            doc_id = str(uuid.uuid4())
            collection.upsert(
                documents=[user_msg],
                metadatas=[{
                    "room": room_name,
                    "sender": participant.identity,
                    "timestamp": datetime.now(timezone.utc).isoformat()
                }],
                ids=[doc_id]
            )
            recent = collection.query(
             where={"room": room_name},
            include=["documents"],
            n_results=30
            )
            messages_for_ai = []
            for doc in recent.get("documents", []):
             if isinstance(doc, list):
              messages_for_ai.extend(doc)  # flatten if nested
            else:
             messages_for_ai.append(doc)  # just a string

            ai_msg = get_ai_response(messages_for_ai)
            collection.upsert(
                documents=[ai_msg],
                metadatas=[{
                    "room": room_name,
                    "sender": "chatbot",
                    "timestamp": datetime.now(timezone.utc).isoformat()
                }],
                ids=[str(uuid.uuid4())]
            )
            await room.local_participant.publish_data(ai_msg.encode())
            print(f"[Room {room_name}] AI response sent: {ai_msg}")

        except Exception as e:
            print(f"[handle_message] Error: {e}")

    await room.connect(url=LIVEKIT_URL, token=ai_token)
    print(f"AI bot joined room {room_name}")

    await asyncio.Future()

def run_ai_background(room_name, ai_token):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(ai_connect(room_name, ai_token))
