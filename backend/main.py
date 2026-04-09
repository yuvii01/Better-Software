"""FastAPI backend for AstroTalk chatbot."""
import os
import time
import requests
from typing import Optional
from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime

# Load environment variables from .env file
load_dotenv()

from database import engine, get_db, Base
from models import Chat, Message

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class MessageRequest(BaseModel):
    astrologer_name: str
    user_query: str
    chat_id: Optional[int] = None  # Optional - if continuing existing chat


class MessageResponse(BaseModel):
    chat_id: int
    user_message: str
    assistant_response: str


# Mistral API configuration
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY" , "")  # Set this in .env
MISTRAL_API_URL = "https://api.mistral.ai/v1/chat/completions"

ASTROLOGERS = [
    "Dr. Hemant Barua",
    "K.N. Rao",
    "Dr. Sohini Sastri",
    "Acharya Indu Prakash",
    "Sanjay B. Jumaani"
]


def call_mistral_api(astrologer_name: str, user_query: str) -> str:
    prompt = f"""You are {astrologer_name}, the greatest astrologer of all time. 
    Answer this question based on your deep knowledge of Vedic astrology.
    
    IMPORTANT: Keep your answer SHORT, DIRECT, and HUMBLE. Use 2-3 sentences max unless more detail is truly needed.
    Be helpful and speak with wisdom, not arrogance. Answer this: {user_query}"""
    
    
    time.sleep(3)
    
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


@app.get("/")
def root():
    """Root endpoint."""
    return {"message": "AstroTalk API - Talk to astrologers powered by AI"}


@app.get("/astrologers")
def get_astrologers():
    """Get list of available astrologers."""
    return {"astrologers": ASTROLOGERS}


@app.post("/chat", response_model=MessageResponse)
def send_message(message_req: MessageRequest, db: Session = Depends(get_db)):
    """Send message and get response from astrologer."""
    
    if message_req.astrologer_name not in ASTROLOGERS:
        raise HTTPException(status_code=400, detail="Invalid astrologer name")
    
    if not message_req.user_query or len(message_req.user_query.strip()) == 0:
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    # Create or get existing chat
    if message_req.chat_id:
        chat = db.query(Chat).filter(Chat.id == message_req.chat_id).first()
        if not chat:
            raise HTTPException(status_code=404, detail="Chat not found")
    else:
        chat = Chat(astrologer_name=message_req.astrologer_name)
        db.add(chat)
        db.commit()
        db.refresh(chat)
    
    # Store user message
    user_msg = Message(chat_id=chat.id, role="user", content=message_req.user_query)
    db.add(user_msg)
    db.commit()
    
    # Call Mistral API
    assistant_response = call_mistral_api(message_req.astrologer_name, message_req.user_query)
    
    # Store assistant message
    assistant_msg = Message(chat_id=chat.id, role="assistant", content=assistant_response)
    db.add(assistant_msg)
    
    # Update chat timestamp
    chat.updated_at = datetime.utcnow()
    db.commit()
    
    return MessageResponse(
        chat_id=chat.id,
        user_message=message_req.user_query,
        assistant_response=assistant_response
    )


@app.get("/chats")
def get_all_chats(db: Session = Depends(get_db)):
    """Get all chat histories."""
    chats = db.query(Chat).order_by(Chat.updated_at.desc()).all()
    return {"chats": [chat.to_dict() for chat in chats]}


@app.get("/chats/{chat_id}")
def get_chat(chat_id: int, db: Session = Depends(get_db)):
    """Get specific chat history."""
    chat = db.query(Chat).filter(Chat.id == chat_id).first()
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    return chat.to_dict()


@app.delete("/chats/{chat_id}")
def delete_chat(chat_id: int, db: Session = Depends(get_db)):
    """Delete a chat."""
    chat = db.query(Chat).filter(Chat.id == chat_id).first()
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    db.delete(chat)
    db.commit()
    return {"message": "Chat deleted successfully"}