# 🌟 AstroTalk - Startup Guide

## Quick Start (Single Command)

### **Windows:**
```bash
start-dev.bat
```

### **Mac/Linux:**
```bash
./start-dev.sh
chmod +x start-dev.sh  # First time only
```

---

## Manual Setup (If You Prefer)

### **Prerequisites:**
- Node.js (v16+) from https://nodejs.org/
- Python (v3.8+) from https://python.org/

### **Step 1: Install Root Dependencies**
```bash
npm install
```

### **Step 2: Setup Backend**
```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install Python packages
pip install -r requirements.txt
```

### **Step 3: Configure Mistral API**
Edit `backend/.env`:
```
MISTRAL_API_KEY=your_mistral_api_key_here
```

Get your key from: https://console.mistral.ai/

### **Step 4: Setup Frontend**
```bash
cd frontend
npm install
```

### **Step 5: Run Both Servers**

**Option A: Concurrently (Single Command)**
```bash
npm run dev
```

**Option B: Separate Terminals**

Terminal 1 (Backend):
```bash
cd backend
python app.py
```

Terminal 2 (Frontend):
```bash
cd frontend
npm run dev
```

---

## ✅ When Ready

- 🔮 Backend: http://127.0.0.1:5000
- 🌐 Frontend: http://localhost:5173

---

## 🛠️ Available Commands

From root directory:

```bash
npm run dev              # Run both frontend & backend
npm run dev:backend      # Run only backend
npm run dev:frontend     # Run only frontend
npm run build            # Build frontend for production
npm run preview          # Preview production build
```

---

## 🐛 Troubleshooting

### Backend won't start
- Check Python is installed: `python --version`
- Activate virtual environment
- Check if port 5000 is free
- Ensure `.env` file has `MISTRAL_API_KEY`

### Frontend won't start
- Check Node.js is installed: `node --version`
- Delete `node_modules` and run `npm install` again
- Check if port 5173 is free

### API calls failing
- Ensure backend is running on 127.0.0.1:5000
- Check `.env` file has valid Mistral API key
- Check browser console for error details

---

## 📁 Project Structure

```
task-manager/
├── backend/                 # Flask backend
│   ├── app.py              # Main Flask app & routes
│   ├── models.py           # Database models
│   ├── database.py         # Database setup
│   ├── requirements.txt     # Python dependencies
│   └── .env                # API keys
├── frontend/               # React frontend
│   ├── src/
│   │   ├── App.jsx        # Main chat component
│   │   └── App.css        # Styling
│   └── package.json
├── package.json            # Root package with concurrently
└── start-dev.bat/.sh       # Quick start scripts
```

---

Happy chatting with the astrologers! 🔮✨

