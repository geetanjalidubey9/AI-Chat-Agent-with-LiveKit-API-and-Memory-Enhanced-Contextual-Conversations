from flask import Flask, request,jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from routes.routes import token_gen
load_dotenv()
app = Flask(__name__)
CORS(app)
app.register_blueprint(token_gen, url_prefix="/api")
@app.route("/")
def home():
    return {"message": "Backend running with ChromaDB!"}

if __name__ == "__main__":
    app.run(port=5000, debug=True, use_reloader=False)