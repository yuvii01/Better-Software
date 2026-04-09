# claude.md - AI Agent Instructions for AstroTalk

This file documents how AI agents (Claude, Mistral, etc.) were guided to build and maintain AstroTalk.

## 🎯 Core Constraints

### 1. Framework Requirements
- **Backend MUST be Flask** (not FastAPI, not Django)
- **Frontend MUST be React** (not Vue, not Svelte)
- **Database MUST be relational** (SQLite for dev, PostgreSQL for prod)
- Reason: Assessment explicitly requires these stacks

### 2. Code Quality Standards
- **No clever code**: Prefer explicit over implicit
- **Readability first**: Use clear variable names and comments
- **Validation everywhere**: Check inputs before processing
- **Error handling**: Use try-except, return meaningful errors
- **Type hints**: Not required but appreciated for clarity

### 3. Architecture Principles
- **Separation of concerns**: Routes ≠ Models ≠ Business logic
- **Single responsibility**: Each function does one thing
- **DRY principle**: Don't repeat code
- **Fail safely**: Handle errors gracefully, don't crash

---

## 📋 Backend Specifications

### Flask Setup
```python
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})
load_dotenv()

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
```

**Rules:**
- Always include CORS()
- Always load .env with load_dotenv()
- Always use jsonify() for responses
- Always return (data, status_code) tuples

### Database Patterns
```python
from sqlalchemy.orm import Session

db = SessionLocal()
try:
    # do work
    db.commit()
except Exception as e:
    db.rollback()
    return error_response()
finally:
    db.close()
```

**Rules:**
- Every route gets its own db session
- Always close in finally block
- Don't let requests hold db connections

### Error Responses
```python
# DO
return jsonify({"error": "Invalid astrologer"})400

# DON'T
return {"error": "Invalid astrologer"}  # Missing status code
raise HTTPException()  # Wrong framework
```

**Rules:**
- Always include status code
- Use consistent error object format
- Return meaningful error messages

---

## 🎨 Frontend Specifications

### Component Structure
```javascript
function App() {
  const [state, setState] = useState(null)
  
  useEffect(() => {
    // setup
  }, [])
  
  const handleAction = async (e) => {
    // event handler
  }
  
  return (
    <div>
      {/* JSX */}
    </div>
  )
}
```

**Rules:**
- Use functional components with hooks (no class components)
- Props before methods before JSX
- Keep components focused and small
- Use descriptive variable names

### API Communication
```javascript
const API_URL = 'http://127.0.0.1:5000'

const handleSendMessage = async (e) => {
  e.preventDefault()
  
  // Validate
  if (!selectedAstrologer) {
    alert('Please select an astrologer')
    return
  }
  
  // Fetch
  try {
    const response = await fetch(`${API_URL}/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        astrologer_name: selectedAstrologer,
        user_query: userQuery,
        chat_id: currentChatId,
      }),
    })
    
    const data = await response.json()
    
    if (response.ok) {
      // handle success
    } else {
      alert('Error: ' + data.error)
    }
  } catch (error) {
    console.error('Error:', error)
    alert('Failed to send message')
  }
}
```

**Rules:**
- Always validate before API calls
- Always include try-catch
- Always check response.ok
- Always show user feedback (success or error)
- Always log errors to console

---

## 🔮 Mistral AI Prompt Engineering

### System Prompt Template
```
You are {astrologer_name}, the greatest astrologer of all time.
Answer this question based on your deep knowledge of Vedic astrology.

IMPORTANT: Keep your answer SHORT, DIRECT, and HUMBLE. 
Use 2-3 sentences max unless more detail is truly needed.
Be helpful and speak with wisdom, not arrogance.

Answer this: {user_query}
```

**Why this format:**
- Clear role specification
- Explicit constraints (SHORT, DIRECT, HUMBLE)
- Reasoning for constraints (2-3 sentences max)
- Safeguard against arrogance

### Configuration Rules
- `max_tokens: 250` - Enforces brevity
- `model: "mistral-small"` - Fast and cost-effective
- `timeout: 30` - Prevents hanging

---

## 🧪 What AI Agents Can Do

### ✅ DO These Things
- Generate Flask routes with proper structure
- Create SQLAlchemy models with relationships
- Write React components with hooks
- Generate CSS for styling
- Create database query patterns
- Write error handling boilerplate
- Generate CRUD operations
- Create test scaffolding

### ❌ DON'T Do These Things
- Change framework from Flask/React/SQLite
- Skip error handling
- Remove validation
- Make code overly clever
- Return responses without status codes
- Forget to close database connections
- Mix business logic with route handlers
- Create circular dependencies
- Use outdated React patterns (class components)

---

## 🔍 Code Review Checklist for AI Output

When AI generates code, verify:

### Backend (Flask)
- [ ] Routes decorated with @app.route() and methods=[]
- [ ] All database operations wrapped in try/except/finally
- [ ] Status codes included in ALL responses
- [ ] Inputs validated before processing
- [ ] Error messages are user-friendly
- [ ] CORS not overly permissive in production
- [ ] No hardcoded secrets (use .env)
- [ ] No SQL injection vulnerabilities

### Frontend (React)
- [ ] useEffect has dependency array
- [ ] No infinite loops
- [ ] try-catch around fetch calls
- [ ] Error states displayed to user
- [ ] API_URL matches backend port
- [ ] Keys provided in lists
- [ ] Event handlers prevent default when needed
- [ ] Proper loading/disabled states

### Database
- [ ] Foreign keys defined
- [ ] NOT NULL constraints where appropriate
- [ ] Timestamps (created_at, updated_at) included
- [ ] Indexes on frequently queried fields
- [ ] No redundant data

---

## 📁 File Organization Rules

```
backend/
  ├── app.py              # Routes only
  ├── models.py           # Models only
  ├── database.py         # Connection only
  ├── requirements.txt    # Dependencies
  └── .env                # Secrets

frontend/
  ├── src/
  │   ├── App.jsx         # Main component
  │   ├── App.css         # Styling
  │   └── index.js        # Entry
  └── package.json
```

**Rules:**
- One concern per file
- No circular imports
- All imports at top
- Models in models.py
- Routes in app.py
- Config in database.py

---

## 🚀 Deployment Considerations

When generating production code, remember:
- SQLite → PostgreSQL
- debug=True → debug=False
- CORS "*" → specific domains
- .env must be configured
- Add logging
- Add monitoring
- Use environment variables for all secrets

---

## 🔒 Security Rules

### Never Do These
- ❌ Hardcode API keys
- ❌ Use SELECT * with untrusted input
- ❌ Trust user input (always validate)
- ❌ Return stack traces to users
- ❌ Store passwords in plaintext
- ❌ Use eval() or exec()
- ❌ Skip HTTPS in production

### Always Do These
- ✅ Use parameterized queries (SQLAlchemy does this)
- ✅ Validate all inputs
- ✅ Sanitize error messages
- ✅ Use .env for secrets
- ✅ Log suspicious activity
- ✅ Rate limit API calls
- ✅ Use HTTPS in production

---

## 📊 Testing Expectations

### Minimum Tests
```python
# Backend
def test_get_astrologers():
    response = client.get('/astrologers')
    assert response.status_code == 200
    assert 'astrologers' in response.json

def test_empty_query_rejected():
    response = client.post('/chat', json={
        'astrologer_name': 'Dr. Hemant Barua',
        'user_query': ''
    })
    assert response.status_code == 400
```

### Frontend Testing
- Manual testing of happy path
- Error state testing
- Loading state testing
- Empty data testing

---

## 📝 Documentation Requirements

When generating code, also generate:
- [ ] Docstrings for functions
- [ ] Comments for complex logic
- [ ] README section explaining feature
- [ ] API documentation in code or docs
- [ ] Example usage patterns

---

## 🎓 Learning from Mistakes

If you see issues with:
- **Performance**: Suggest database indexes, caching
- **Security**: Flag validation gaps, data leaks
- **Maintainability**: Suggest refactoring, comments
- **UX**: Suggest error messages, loading states

Always explain:
1. What the issue is
2. Why it's a problem
3. How to fix it
4. Why your fix is better

---

## 🚨 Red Flags (Stop and Ask)

If the request asks to:
- Remove error handling → ASK: "Should we handle this error?"
- Skip validation → ASK: "Should we validate this input?"
- Change frameworks → ASK: "Assessment requires Flask/React"
- Add proprietary code → ASK: "Is this allowed in the assessment?"
- Use outdated patterns → ASK: "Should we use modern React hooks?"

---

## 🎯 Assessment Alignment

This project must demonstrate:
- ✅ **Clarity**: Code is understandable, not clever
- ✅ **Correctness**: Validation and error handling everywhere
- ✅ **Structure**: Clear separation of concerns
- ✅ **Safety**: No crashes, handles edge cases
- ✅ **Resilience**: New features don't break old ones
- ✅ **Testability**: Code can be verified
- ✅ **Documentation**: Technical decisions explained
- ✅ **AI Usage**: Generated code reviewed and verified

---

## 📞 Questions for AI Agents

When uncertain, ask:
1. "Should this be in app.py or models.py?"
2. "What validation is missing?"
3. "Should this return 400 or 422?"
4. "Is this SQL injection safe?"
5. "Should I add an index to this field?"
6. "What if the API times out?"
7. "Should this be cached?"
8. "Is this CORS configuration secure?"

---

**Last Updated**: April 9, 2026

**Maintained by**: Human developer (AI assists only)
