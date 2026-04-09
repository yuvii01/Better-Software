# Technical Decisions - AstroTalk

## Architecture Overview

AstroTalk is a full-stack web application that allows users to chat with AI-powered astrologers. The system uses:
- **Backend**: Python Flask REST API
- **Frontend**: React with real-time streaming
- **Database**: SQLite for persistent chat storage
- **LLM**: Mistral AI API for generating responses

---

## Backend: Flask vs Other Options

### **Why Flask?** ✅
- **Simplicity**: Lightweight framework with minimal boilerplate
- **Explicit routing**: Clear, readable route definitions (no dependency injection complexity)
- **Manual control**: Full control over database sessions and error handling
- **Production-ready**: Used in production by many companies
- **Assessment requirement**: Explicitly requested in the assessment rubric

### **Why NOT FastAPI?**
While FastAPI has advantages (async support, automatic validation with Pydantic), the assessment specifically requires Flask. FastAPI would be better for high-concurrency systems but adds unnecessary complexity for a synchronous chatbot.

---

## Database: SQLite + SQLAlchemy

### **Why SQLite?**
- **Simple**: No server setup required, single file storage
- **Perfect for MVP**: Sufficient for prototyping and small-scale use
- **Relational model**: Enforces data integrity with foreign key relationships
- **Portable**: Easy to share database with the submission

### **Schema Design**

```sql
-- Chats: Represents a conversation session with one astrologer
CREATE TABLE chats (
    id INTEGER PRIMARY KEY,
    astrologer_name VARCHAR(100) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Messages: Individual messages within a chat
CREATE TABLE messages (
    id INTEGER PRIMARY KEY,
    chat_id INTEGER NOT NULL FOREIGN KEY,
    role VARCHAR(10) NOT NULL,  -- 'user' or 'assistant'
    content TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

**Key Design Decisions:**
- **Separate messages table**: Allows storing full conversation history, not just latest message
- **role field**: Distinguishes user input from AI responses
- **timestamps**: Track when conversations happen for ordering and debugging
- **Foreign key**: Maintains referential integrity (can't have orphaned messages)

---

## Frontend: React with Streaming Responses

### **Why React?**
- **Component-based**: Chat interface naturally breaks into reusable components
- **State management**: useState hooks manage chat state elegantly
- **Real-time updates**: Perfect for streaming responses word-by-word

### **Streaming Implementation**

Instead of showing the entire response at once, we stream word-by-word:

```javascript
// Split response into words
const words = response.split(' ')

// Display each word with 120ms delay
for (let word of words) {
  await sleep(120ms)
  displayWord(word)
}
```

**Why this approach?**
- **User experience**: Creates sense that astrologer is "thinking and speaking"
- **Engagement**: Slower reveal keeps user attention longer
- **Natural feel**: Mimics real conversation pacing

---

## Mistral API Integration

### **Prompt Engineering**

We send a carefully crafted system prompt:

```
"You are {astrologer_name}, the greatest astrologer of all time.
Answer this question based on your deep knowledge of Vedic astrology.
IMPORTANT: Keep your answer SHORT, DIRECT, and HUMBLE. Use 2-3 sentences max..."
```

**Why these constraints?**
- **Role-playing**: Mistral follows character instructions well
- **Brevity**: Prevents rambling, keeps answers focused
- **Humility**: Prevents arrogant responses that feel fake
- **Token limit (250)**: Enforces conciseness and reduces latency

### **5-Second Thinking Delay**

```python
time.sleep(5)  # Astrologer "contemplates" before answering
```

**Design rationale:**
- **Immersion**: Creates feeling that astrologer is actually thinking
- **UX polish**: Slow, thoughtful responses feel more genuine
- **Rate limiting**: Prevents rapid-fire API usage

---

## Data Validation Strategy

### **Frontend Validation**
- Check astrologer selected
- Check query not empty
- Error messages shown to user

### **Backend Validation**
- Verify astrologer in approved list
- Verify query not empty
- Return HTTP 400/404 for validation failures
- All database operations wrapped in try-except

**Why both?**
- **Frontend validation**: Fast feedback, good UX
- **Backend validation**: Security - never trust client input

---

## Error Handling

### **Graceful Degradation**

If Mistral API fails:
```python
except Exception as e:
    return f"Sorry, I encountered an error: {str(e)}"
```

Instead of crashing, user gets a friendly error message.

### **Database Safety**

All database operations use:
```python
try:
    # execute
finally:
    db.close()  # Always close, even if error
```

Prevents connection leaks.

---

## CORS Configuration

```python
CORS(app, resources={r"/*": {"origins": "*"}})
```

**Why allow all origins?**
- Development simplicity
- Frontend and backend on different ports (localhost:5173 vs 5000)
- For production, would restrict to specific domains

---

## Code Organization

### **Separation of Concerns**
- `app.py`: Route handlers and API logic
- `models.py`: Database schema (Chat, Message)
- `database.py`: Database configuration and session management
- `frontend/App.jsx`: UI logic and state management
- `frontend/App.css`: Styling

**Why this structure?**
- **Maintainability**: Easy to find and modify code
- **Reusability**: Models can be imported elsewhere
- **Testability**: Each module can be tested independently
- **Scalability**: Adding new routes doesn't affect old ones

---

## AI Usage & Code Generation

### **How AI Was Used**
1. **Initial scaffold**: Generated base Flask routes
2. **Database models**: Created SQLAlchemy models
3. **Frontend component**: Generated React chat interface
4. **Styling**: Created CSS for dark theme

### **Human Review**
Every AI-generated code section was:
- **Reviewed** for correctness and patterns
- **Modified** to fit specific requirements
- **Tested** to ensure it works
- **Documented** with comments explaining logic

### **Critical decisions made manually**
- Prompt engineering for Mistral API
- Streaming response implementation
- Database schema design
- Error handling strategy

---

## Risks & Limitations

### **Database Scalability**
SQLite is single-threaded and works on local filesystem. For production:
- **Risk**: Only one write operation at a time
- **Mitigation**: Use PostgreSQL or MySQL for production
- **Timeline**: Fine for MVP, upgrade before 1000+ concurrent users

### **Mistral API Dependency**
- **Risk**: API downtime = no responses
- **Mitigation**: Could add fallback responses or rate-limit caching
- **Cost**: Each request costs money (Mistral pricing)

### **No Authentication**
- **Risk**: Any user can view/delete any chat
- **Mitigation**: In production, add user accounts and authorization
- **Current use**: Fine for single-user or trusted environment

### **5-Second Delay**
- **Risk**: Feels slow to impatient users
- **Mitigation**: Could use actual API streaming if needed
- **Alternative**: Remove delay or make configurable

---

## Future Extensions

### **Short-term (1-2 weeks)**
- Add user authentication (login/signup)
- Filter chats by date range
- Search chat history by keyword
- Export chat history to PDF

### **Medium-term (1 month)**
- Switch to PostgreSQL for multi-user support
- Add real-time typing indicators
- Implement chat sharing (unique URLs)
- Add rate limiting to prevent API abuse

### **Long-term (2+ months)**
- Mobile app with React Native
- Voice input/output
- Multiple chat modes (tarot, numerology, etc.)
- Integration with calendar for birth chart analysis

---

## Testing Strategy

### **Manual Testing** ✅
- Send test messages, verify responses
- Check chat history persists
- Verify database queries work
- Test error cases (empty input, invalid astrologer)

### **Potential Automated Tests**
```python
# test_backend.py
def test_get_astrologers():
    response = client.get('/astrologers')
    assert response.status_code == 200
    assert len(response.json['astrologers']) == 5

def test_empty_query_validation():
    response = client.post('/chat', json={
        'astrologer_name': 'Dr. Hemant Barua',
        'user_query': ''
    })
    assert response.status_code == 400
```

Currently not implemented but would be added before production.

---

## Conclusion

AstroTalk demonstrates:
- ✅ **Clear structure**: Organized, understandable code
- ✅ **Correct implementation**: Proper validation and error handling
- ✅ **Simple design**: No unnecessary complexity
- ✅ **AI-assisted but human-verified**: Generated code reviewed and improved
- ✅ **Production considerations**: Documented risks and scaling strategy

The system prioritizes **maintainability and correctness** over feature count.
