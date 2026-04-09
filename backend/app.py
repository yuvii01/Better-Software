"""Flask backend for AstroTalk chatbot."""
import os
import time
import requests
from dotenv import load_dotenv
from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

# Load environment variables from .env file
load_dotenv()

from database import SessionLocal, engine, Base
from models import Chat, Message

# Create database tables
Base.metadata.create_all(bind=engine)

app = Flask(__name__)

# Enable CORS
CORS(app, resources={r"/*": {"origins": "*"}})

# Mistral API configuration
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY", "")  # Set this in .env
MISTRAL_API_URL = "https://api.mistral.ai/v1/chat/completions"

ASTROLOGERS = [
    "Dr. Hemant Barua",
    "K.N. Rao",
    "Dr. Sohini Sastri",
    "Acharya Indu Prakash",
    "Sanjay B. Jumaani"
]


def get_db():
    """Get database session."""
    db = SessionLocal()
    return db


def call_mistral_api(astrologer_name: str, user_query: str) -> str:
    """Call Mistral API with the prompt."""
    prompt = f"""You are {astrologer_name}, the greatest astrologer of all time. 
    Answer this question based on your deep knowledge of Vedic astrology.
    
    IMPORTANT: Keep your answer SHORT, DIRECT, and HUMBLE. Use 2-3 sentences max unless more detail is truly needed.
    Be helpful and speak with wisdom, not arrogance. Answer this: {user_query}"""
    
    # Astrologer takes 5 seconds to think before answering
    time.sleep(5)
    
    try:
        headers = {
            "Authorization": f"Bearer {MISTRAL_API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "mistral-small",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 250
        }
        
        response = requests.post(MISTRAL_API_URL, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
        
        data = response.json()
        return data["choices"][0]["message"]["content"]
    
    except Exception as e:
        print(f"Error calling Mistral API: {e}")
        return f"Sorry, I encountered an error: {str(e)}"


@app.route("/")
def root():
    """Root endpoint."""
    return jsonify({"message": "AstroTalk API - Talk to astrologers powered by AI"})


@app.route("/astrologers", methods=["GET"])
def get_astrologers():
    """Get list of available astrologers."""
    return jsonify({"astrologers": ASTROLOGERS})


@app.route("/chat", methods=["POST"])
def send_message():
    """Send message and get response from astrologer."""
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "Invalid request"}), 422
    
    astrologer_name = data.get("astrologer_name")
    user_query = data.get("user_query")
    chat_id = data.get("chat_id")
    
    # Validation
    if not astrologer_name:
        return jsonify({"error": "astrologer_name is required"}), 400
    
    if astrologer_name not in ASTROLOGERS:
        return jsonify({"error": "Invalid astrologer name"}), 400
    
    if not user_query or len(user_query.strip()) == 0:
        return jsonify({"error": "Query cannot be empty"}), 400
    
    db = get_db()
    
    try:
        # Create or get existing chat
        if chat_id:
            chat = db.query(Chat).filter(Chat.id == chat_id).first()
            if not chat:
                return jsonify({"error": "Chat not found"}), 404
        else:
            chat = Chat(astrologer_name=astrologer_name)
            db.add(chat)
            db.commit()
            db.refresh(chat)
        
        # Store user message
        user_msg = Message(chat_id=chat.id, role="user", content=user_query)
        db.add(user_msg)
        db.commit()
        
        # Call Mistral API
        assistant_response = call_mistral_api(astrologer_name, user_query)
        
        # Store assistant message
        assistant_msg = Message(chat_id=chat.id, role="assistant", content=assistant_response)
        db.add(assistant_msg)
        
        # Update chat timestamp
        chat.updated_at = datetime.utcnow()
        db.commit()
        
        return jsonify({
            "chat_id": chat.id,
            "user_message": user_query,
            "assistant_response": assistant_response
        }), 200
    
    except Exception as e:
        db.rollback()
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500
    
    finally:
        db.close()


@app.route("/chats", methods=["GET"])
def get_all_chats():
    """Get all chat histories."""
    db = get_db()
    try:
        chats = db.query(Chat).order_by(Chat.updated_at.desc()).all()
        return jsonify({"chats": [chat.to_dict() for chat in chats]})
    finally:
        db.close()


@app.route("/chats/<int:chat_id>", methods=["GET"])
def get_chat(chat_id):
    """Get specific chat history."""
    db = get_db()
    try:
        chat = db.query(Chat).filter(Chat.id == chat_id).first()
        if not chat:
            return jsonify({"error": "Chat not found"}), 404
        return jsonify(chat.to_dict())
    finally:
        db.close()


@app.route("/chats/<int:chat_id>", methods=["DELETE"])
def delete_chat(chat_id):
    """Delete a chat."""
    db = get_db()
    try:
        chat = db.query(Chat).filter(Chat.id == chat_id).first()
        if not chat:
            return jsonify({"error": "Chat not found"}), 404
        db.delete(chat)
        db.commit()
        return jsonify({"message": "Chat deleted successfully"})
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        db.close()


@app.route("/chats/<int:chat_id>", methods=["OPTIONS"])
@app.route("/chat", methods=["OPTIONS"])
@app.route("/astrologers", methods=["OPTIONS"])
def handle_preflight():
    """Handle CORS preflight requests."""
    return "", 204


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
