from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
from routes.routes import token_gen 

load_dotenv()

app = Flask(__name__)
CORS(app)

# Register Blueprint
app.register_blueprint(token_gen, url_prefix="/api")

if __name__ == "__main__":
    app.run(debug=True)

def home():
    return {"message": "Backend running!"}

# @app.route("/ai-response", methods=["POST"])
# def ai_response():
#     data = request.json
#     user_msg = data.get("message")

#     # Call OpenRouter / Gemini
#     url = "https://openrouter.ai/api/v1/chat/completions"
#     headers = {"Authorization": f"Bearer {OPENROUTER_API_KEY}"}
#     payload = {
#         "model": "openai/gpt-oss-20b:free",
#         "messages": [{"role": "user", "content": user_msg}],
#         "max_tokens": 200
#     }

#     resp = requests.post(url, json=payload, headers=headers)
#     ai_msg = resp.json()["choices"][0]["message"]["content"]

#     return jsonify({"response": ai_msg})

# @app.route("/api/documents/", methods=["POST"])
# def add_documents():
#     try:
#         request_body = request.get_json()
#         ids = request_body.get('ids')
#         documents = request_body.get('documents')
#         metadatas = request_body.get('metadatas')
        
#         collection = get_chroma_collection()

#         collection.add(
#             ids=ids,
#             documents=documents,
#             metadatas=metadatas,
#         )
#         return jsonify({"message": "Documents added successfully", "ids": ids}), 200
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5000, debug=True)
