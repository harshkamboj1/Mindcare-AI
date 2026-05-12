# MindCare AI — Mental Health & Wellness Chatbot

## 🚀 How to Run This Project (Step by Step)

### Prerequisites
- **Node.js** installed (v18+) → Download from https://nodejs.org
- **Internet connection** (for MongoDB Atlas & OpenAI API)

### Step 1: Open Terminal
```bash
cd MindCare-AI
```

### Step 2: Install Dependencies
```bash
npm install
```

### Step 3: Check .env File
Make sure the `.env` file exists in the root folder with these keys:
```
MONGO_URI=your_mongodb_connection_string
OPENAI_API_KEY=your_openai_api_key
PORT=4000
SESSION_SECRET=any_random_secret_string
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret
```

### Step 4: Start the Server
```bash
npm start
```
You should see:
```
✅ MongoDB connected (mindcare_ai)
🧠 MindCare AI running at http://localhost:4000
```

### Step 5: Open in Browser
Go to **http://localhost:4000**

That's it! 🎉

---

## 📁 Project Structure
```
MindCare-AI/
├── .env                    ← API keys (NEVER share publicly!)
├── package.json            ← Dependencies
├── backend/
│   ├── server.js           ← Main server
│   ├── models/             ← MongoDB schemas
│   └── routes/             ← API endpoints
└── frontend/
    ├── index.html          ← Chat page
    ├── login.html          ← Auth page
    ├── css/style.css       ← Styling
    └── js/app.js           ← Frontend logic
```

## 🌐 Deploy on Render
1. Push code to GitHub
2. Go to render.com → New → Web Service
3. Connect your GitHub repo
4. Build Command: `npm install`
5. Start Command: `node backend/server.js`
6. Add Environment Variables from `.env`
7. Deploy!
