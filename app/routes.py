from flask import Blueprint, request, jsonify
from app.chatbot import generate_response
from app.translator import detect_language, translate_to_english, translate_from_english

routes = Blueprint("routes", __name__)

@routes.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "")

    # Detect language
    lang = detect_language(user_message)

    # Translate to English
    english_input = translate_to_english(user_message, lang)

    # Generate response
    english_response = generate_response(english_input)

    # Translate back
    final_response = translate_from_english(english_response, lang)

    return jsonify({"response": final_response, "language": lang})
