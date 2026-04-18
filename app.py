from flask import Flask, render_template, request, jsonify
import os
from rag import get_answer, add_document
from file_processor import process_file

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json["message"]
    reply = get_answer(msg)
    return jsonify({"reply": reply})

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]

    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    text = process_file(path)
    add_document(text)

    return jsonify({"message": "📄 File uploaded & learned!"})

if __name__ == "__main__":
    app.run(debug=True)