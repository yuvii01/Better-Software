# AstroTalk - AI-Powered Astrological Chatbot

A full-stack web application that lets users chat with AI-powered astrologers powered by Mistral AI. Built with Flask, React, and SQLite.

## 🌟 Features

- **Chat with Famous Astrologers**: Choose from 5 renowned Vedic astrologers
- **AI-Generated Responses**: Powered by Mistral AI with custom prompts
- **Chat History**: All conversations automatically saved to database
- **Word-by-Word Streaming**: Responses appear gradually for natural feel
- **5-Second Thinking Delay**: Astrologer "contemplates" before answering
- **Full Conversation Context**: Load and continue previous conversations
- **Beautiful Dark UI**: Modern, immersive interface

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React)                        │
│  - Real-time streaming responses                            │
│  - Chat history sidebar                                     │
│  - Astrologer selection                                     │
└────────────────┬────────────────────────────────────────────┘
                 │ HTTP/JSON
┌────────────────▼────────────────────────────────────────────┐
│                  Backend (Flask)                            │
│  - Route handlers: /astrologers, /chat, /chats              │
│  - Mistral API integration                                  │
│  - Request validation & error handling                      │
└────────────────┬────────────────────────────────────────────┘
                 │ SQL
┌────────────────▼────────────────────────────────────────────┐
│              Database (SQLite)                              │
│  - chats table: session metadata                            │
│  - messages table: user & assistant messages               │
└─────────────────────────────────────────────────────────────┘
```

## 🛠️ Tech Stack

### Backend
- **Framework**: Flask 3.0.0
- **Database**: SQLite + SQLAlchemy ORM
- **LLM**: Mistral AI API
- **CORS**: flask-cors
- **Environment**: python-dotenv

### Frontend
- **Framework**: React 19.2.4
- **Bundler**: Vite
- **Styling**: CSS with dark theme

### Developer Tools
- **Concurrency**: concurrently (run both servers at once)
- **Python Version**: 3.8+
- **Node Version**: 16+

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- Mistral API key (free tier available)

## 🚀 Quick Start

### 1. Clone/Setup
```bash
# Navigate to project
cd task-manager
```

### 2. Install Dependencies
```bash
npm install
cd backend && pip install -r requirements.txt && cd ..
cd frontend && npm install && cd ..
```

### 3. Configure API Key
Create/edit `backend/.env`:
```
MISTRAL_API_KEY=your_api_key_here
```

Get free API key: https://console.mistral.ai/

### 4. Run Both Servers
```bash
npm run dev
```

**Servers start on:**
- 🔮 Backend: http://127.0.0.1:5000
- 🌐 Frontend: http://localhost:5173

## 📖 Project Structure

```
task-manager/
├── backend/
│   ├── app.py              # Flask routes & Mistral integration
│   ├── models.py           # Chat, Message SQLAlchemy models
│   ├── database.py         # SQLite setup & session management
│   ├── requirements.txt     # Python dependencies
│   ├── .env                # API keys (gitignored)
│   └── astrotalk.db        # SQLite database (auto-created)
├── frontend/
│   ├── src/
│   │   ├── App.jsx         # Main React component
│   │   ├── App.css         # Styling
│   │   └── index.js        # Entry point
│   ├── vite.config.js
│   └── package.json
├── package.json            # Root npm config with concurrently
├── TECHNICAL_DECISIONS.md  # Architecture & design details
├── STARTUP_GUIDE.md        # Setup instructions
└── README.md               # This file
```

## 🎯 Key Features Explained

### Chat with Astrologers
Select from 5 famous Vedic astrologers:
- Dr. Hemant Barua
- K.N. Rao
- Dr. Sohini Sastri
- Acharya Indu Prakash
- Sanjay B. Jumaani

### Persistent Chat History
- Every message automatically saved to database
- Load previous conversations from sidebar
- Delete chats individually

### Streaming Responses
Responses appear word-by-word (120ms per word) instead of all at once:
- Creates natural, engaging feel
- Mimics real conversation pacing
- Shows blinking cursor while typing

### Intelligent Prompting
Custom system prompt instructs Mistral to:
- Stay in character as selected astrologer
- Keep answers short (2-3 sentences max)
- Be helpful and humble, not arrogant
- Use Vedic astrology knowledge

## 🔌 API Endpoints

### GET `/`
Root endpoint
```bash
curl http://127.0.0.1:5000/
```

### GET `/astrologers`
Get list of available astrologers
```bash
curl http://127.0.0.1:5000/astrologers
```

### POST `/chat`
Send message, get response
```bash
curl -X POST http://127.0.0.1:5000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "astrologer_name": "Dr. Hemant Barua",
    "user_query": "What does my birth chart say?",
    "chat_id": null
  }'
```

### GET `/chats`
Get all chat histories
```bash
curl http://127.0.0.1:5000/chats
```

### GET `/chats/<chat_id>`
Get specific chat with all messages
```bash
curl http://127.0.0.1:5000/chats/1
```

### DELETE `/chats/<chat_id>`
Delete a chat
```bash
curl -X DELETE http://127.0.0.1:5000/chats/1
```

## 📊 Database Schema

### chats table
```sql
CREATE TABLE chats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    astrologer_name VARCHAR(100) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### messages table
```sql
CREATE TABLE messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    chat_id INTEGER NOT NULL,
    role VARCHAR(10) NOT NULL,  -- 'user' or 'assistant'
    content TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (chat_id) REFERENCES chats(id) ON DELETE CASCADE
);
```

## ⚙️ Configuration

### Adjust Response Speed
In `frontend/src/App.jsx`, change the delay per word:
```javascript
// Current: 120ms per word (slower)
await new Promise((resolve) => setTimeout(resolve, 120))

// For faster: use 50
// For slower: use 200
```

### Adjust Thinking Delay
In `backend/app.py`, change the thinking time:
```python
# Current: 5 seconds
time.sleep(5)

# Change to 2 for faster, 10 for more contemplation
```

### Adjust Response Length
In `backend/app.py`, modify the prompt:
```python
# Add to prompt if you want longer responses:
"You can provide 3-4 sentences if needed for clarity."

# Also increase max_tokens from 250 to 500
```

## 🧪 Testing the API

### Using curl
```bash
# Start backend first
cd backend && python app.py

# In another terminal:
curl -X POST http://127.0.0.1:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"astrologer_name":"Dr. Hemant Barua","user_query":"Hello"}'
```

### Using Postman
1. Create POST request to `http://127.0.0.1:5000/chat`
2. Set Content-Type: application/json
3. Add body:
```json
{
  "astrologer_name": "Dr. Hemant Barua",
  "user_query": "Tell me about my future in love",
  "chat_id": null
}
```

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.8+

# Check port 5000 is free
netstat -an | grep 5000  # Windows

# Verify API key set
cat backend/.env  # Should have MISTRAL_API_KEY

# Reinstall dependencies
cd backend && pip install --force-reinstall -r requirements.txt
```

### Frontend won't connect to backend
- Ensure backend is running on 5000
- Check `API_URL` in `App.jsx` matches backend port
- Check browser console (F12) for CORS errors
- Clear browser cache: Ctrl+Shift+Delete

### "No module named 'flask'"
```bash
cd backend
python -m pip install flask flask-cors
```

### API returns 422 error
- Check JSON payload is sending all required fields
- Verify `astrologer_name` is exact match
- Ensure `user_query` is not empty

## 🚀 Deployment (Future)

### Backend
```bash
# Using Gunicorn for production
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Frontend
```bash
npm run build
# Outputs to frontend/dist/
# Deploy dist/ to any static host (Vercel, Netlify, S3, etc.)
```

### Database
Switch from SQLite to PostgreSQL:
```python
# In backend/database.py
DATABASE_URL = "postgresql://user:pass@localhost/astrotalk"
```

## 🔐 Security Considerations

### Current (Development)
- ✅ CORS allows all origins
- ✅ No authentication required
- ✅ SQLite file on disk

### For Production
- 🔒 Restrict CORS to frontend domain
- 🔒 Add user authentication & JWT tokens
- 🔒 Use PostgreSQL instead of SQLite
- 🔒 Implement rate limiting
- 🔒 Use HTTPS
- 🔒 Sanitize database queries (SQLAlchemy ORM does this)

## 💡 Design Decisions

See [TECHNICAL_DECISIONS.md](./TECHNICAL_DECISIONS.md) for detailed explanations of:
- Why Flask instead of FastAPI
- Why SQLite for development
- Database schema reasoning
- Prompt engineering strategy
- Streaming implementation
- Error handling approach
- Future scaling considerations

## 🎓 AI Usage

This project was built with AI assistance (Mistral AI, Claude, etc.) but:
- ✅ Every generated code was reviewed manually
- ✅ Architecture designed by human decisions
- ✅ Prompts engineered specifically
- ✅ Errors were debugged manually
- ✅ Database schema designed manually

See [TECHNICAL_DECISIONS.md](./TECHNICAL_DECISIONS.md) for AI usage details.

## 📚 Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Mistral AI Documentation](https://docs.mistral.ai/)
- [Vite Documentation](https://vitejs.dev/)

## 📝 License

This project is created for an assessment and is for educational purposes.

## 👤 Author

**Yuvraj Maheshwari**

---

## 🤝 Contributing

This is an assessment project. For any questions about the implementation, refer to [TECHNICAL_DECISIONS.md](./TECHNICAL_DECISIONS.md).

---

**Happy exploring the cosmos of astrology! 🌟🔮✨**
