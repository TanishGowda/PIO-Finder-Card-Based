# Quick Start Guide

## 🚀 Get Started in 3 Minutes

### 1️⃣ Backend Setup (2 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment (Windows)
python -m venv venv
venv\Scripts\activate

# OR for Mac/Linux
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with your OpenAI API key
echo "OPENAI_API_KEY=your_key_here" > .env

# Start backend
uvicorn main:app --reload
```

### 2️⃣ Frontend Setup (1 minute)

Open a **new terminal** and run:

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start frontend
npm run dev
```

### 3️⃣ Open Browser

Go to: **http://localhost:3000** 🎉

---

## 📝 Quick Test

Try this issue:
> "I need information about the construction of a school building in my area"

Select any state, click "Find Department", and see the magic! ✨

---

## ⚠️ Important

1. You **must** have an OpenAI API key
2. Both backend (port 8000) and frontend (port 3000) must be running
3. Keep both terminal windows open while using the app

---

## 🛑 Stop Everything

Press `Ctrl+C` in both terminal windows.

---

For detailed instructions, see [README.md](README.md)

