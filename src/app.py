"""Flask application for mimo-study-buddy."""
import os
import asyncio
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
from src.core.engine import StudyBuddyEngine
from src.utils.helpers import extract_subject

load_dotenv()

app = Flask(__name__, template_folder="templates")
engine = StudyBuddyEngine()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze_question():
    data = request.json
    question = data.get("question", "")
    subject = data.get("subject") or extract_subject(question)
    context = data.get("context", "")
    if not question:
        return jsonify({"error": "No question provided"}), 400
    loop = asyncio.new_event_loop()
    result = loop.run_until_complete(engine.process(question, subject, context))
    loop.close()
    return jsonify(result)


@app.route("/api/concept", methods=["POST"])
def explain_concept():
    data = request.json
    concept = data.get("concept", "")
    if not concept:
        return jsonify({"error": "No concept provided"}), 400
    loop = asyncio.new_event_loop()
    result = loop.run_until_complete(engine.get_concept_explanation(concept))
    loop.close()
    return jsonify(result)


@app.route("/api/practice", methods=["POST"])
def practice_problems():
    data = request.json
    topic = data.get("topic", "")
    count = data.get("count", 3)
    if not topic:
        return jsonify({"error": "No topic provided"}), 400
    loop = asyncio.new_event_loop()
    result = loop.run_until_complete(engine.generate_practice(topic, count))
    loop.close()
    return jsonify(result)


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "True").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
