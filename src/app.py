from flask import Flask, request, jsonify
from src.book_orchestrator import get_book_intelligence

app = Flask(__name__)

@app.route("/")
def home():
    return "Book Intelligence Service is running!"

@app.route("/book", methods=["GET"])
def get_book():
    title = request.args.get("title")
    
    if not title:
        return jsonify({"error": "Missing ?title= parameter"}), 400

    result = get_book_intelligence(title)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
