from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import datetime

doc = Document()
style = doc.styles['Normal']
font = style.font; font.name = 'Calibri'; font.size = Pt(11)

PURPLE = RGBColor(0x7C, 0x3A, 0xED)

def h(text, level=1):
    heading = doc.add_heading(text, level=level)
    for run in heading.runs: run.font.color.rgb = PURPLE

def p(text): doc.add_paragraph(text)
def b(text): doc.add_paragraph(text, style='List Bullet')
def code(text):
    pp = doc.add_paragraph()
    r = pp.add_run(text)
    r.font.name = 'Consolas'; r.font.size = Pt(9); r.font.color.rgb = RGBColor(0x33,0x33,0x33)

# ============ COVER ============
pp = doc.add_paragraph(); pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = pp.add_run('MindCare AI — Complete Study Guide'); r.bold = True; r.font.size = Pt(24); r.font.color.rgb = PURPLE
pp2 = doc.add_paragraph(); pp2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = pp2.add_run('From Scratch to Deployment: Everything You Need to Know'); r2.font.size = Pt(14); r2.italic = True
pp3 = doc.add_paragraph(); pp3.alignment = WD_ALIGN_PARAGRAPH.CENTER
pp3.add_run(f'For: Mehakdeep Kaur | 12406498 | {datetime.datetime.now().strftime("%B %Y")}').font.size = Pt(12)
doc.add_paragraph(); doc.add_page_break()

# ============ TABLE OF CONTENTS ============
h('Table of Contents')
toc = [
    '1. What is MindCare AI? (The Big Picture)',
    '2. Folder Structure (Where is Everything?)',
    '3. How We Built It — Step by Step',
    '4. Backend Deep Dive (server.js, routes, models)',
    '5. Frontend Deep Dive (HTML, CSS, JS)',
    '6. The System Prompt — Heart of the AI',
    '7. How Mood Detection Works',
    '8. Authentication System (Google + Email)',
    '9. Usage Limits (Guest/Free/Premium)',
    '10. How to Deploy on Render',
    '11. Complete Q&A — Basic Level',
    '12. Complete Q&A — Intermediate Level',
    '13. Complete Q&A — Advanced Level',
    '14. Quick Revision Cheat Sheet',
]
for item in toc: b(item)
doc.add_page_break()

# ============ 1 ============
h('1. What is MindCare AI?')
p('MindCare AI is a domain-specific AI chatbot built for mental health & wellness support. It uses OpenAI\'s GPT-4o-mini model to have empathetic, human-like conversations about stress, anxiety, depression, sleep, mindfulness, and more.')

h('What makes it special?', 2)
b('Domain-locked — it ONLY talks about mental health. Ask it about coding or cricket? It politely refuses.')
b('Mood Detection — it detects 14 emotional states (happy, sad, anxious, stressed, depressed, crisis, etc.) from every message')
b('Chat History — like ChatGPT/Claude — sidebar with multiple conversations, click to switch, persistent in database')
b('File Upload — users can upload photos (AI analyzes them) and PDFs (text is extracted)')
b('Auth System — Google login + email signup + guest access')
b('Usage Limits — Guest: 5 msgs/day, Free: 20/day, Premium ₹299/mo: 67/day')
b('Crisis Detection — if someone says "I want to die", it provides helpline numbers')
b('Cosmic Aurora UI — animated purple background, glassmorphism, breathing circle animation')

h('What it is NOT:', 2)
b('NOT a trained model — we did NOT train any ML model from scratch')
b('NOT fine-tuning — we did NOT fine-tune GPT-4o-mini')
b('It IS prompt engineering — we control GPT-4o-mini\'s behavior through a carefully designed system prompt')
doc.add_page_break()

# ============ 2 ============
h('2. Folder Structure')
code('''MindCare-AI/
├── .env                      ← API keys & secrets (NEVER push to GitHub!)
├── package.json              ← Project config + dependencies list
├── backend/
│   ├── server.js             ← Main server: Express + MongoDB + Passport setup
│   ├── models/
│   │   ├── Conversation.js   ← MongoDB schema for chat conversations
│   │   ├── ChatUsage.js      ← MongoDB schema for daily usage tracking
│   │   └── User.js           ← MongoDB schema for user accounts
│   └── routes/
│       ├── auth.js           ← Login, signup, Google OAuth routes
│       └── chat.js           ← Chat API + system prompt + mood detection
├── frontend/
│   ├── index.html            ← Main chat page (sidebar + messages + input)
│   ├── login.html            ← Login/signup page
│   ├── css/
│   │   └── style.css         ← All styling (aurora bg, glassmorphism, animations)
│   └── js/
│       └── app.js            ← Frontend logic (state, API calls, DOM updates)
├── make_ppt.py               ← Script to generate presentation
└── create_report.py          ← Script to generate project report''')
doc.add_page_break()

# ============ 3 ============
h('3. How We Built It — Step by Step')

h('Step 1: Initialize the project', 2)
p('We created a new folder and ran `npm init` to create package.json. Then we installed dependencies:')
code('npm install express mongoose dotenv passport passport-google-oauth20 passport-local bcryptjs express-session connect-mongo pdf-parse')

h('Why each dependency?', 2)
b('express — Web server framework. Handles HTTP requests (GET, POST, DELETE)')
b('mongoose — ODM for MongoDB. Lets us define schemas and interact with the database using JavaScript objects')
b('dotenv — Loads environment variables from .env file (API keys, secrets)')
b('passport — Authentication middleware. Manages login sessions')
b('passport-google-oauth20 — Google login strategy for Passport')
b('passport-local — Email/password login strategy for Passport')
b('bcryptjs — Hashes passwords before storing in database (security!)')
b('express-session — Creates user sessions (so users stay logged in)')
b('connect-mongo — Stores sessions in MongoDB instead of memory (persists across server restarts)')
b('pdf-parse — Extracts text from uploaded PDF files')

h('Step 2: Create the database models', 2)
p('We defined 3 MongoDB schemas:')
b('User.js — email, password (hashed), displayName, googleId, isPremium')
b('Conversation.js — userId, title, messages array (role + content + timestamp), lastMood')
b('ChatUsage.js — visitorId, date, count (tracks daily messages per user)')

h('Step 3: Build the backend routes', 2)
p('Two route files:')
b('auth.js — POST /api/auth/signup, POST /api/auth/login, GET /api/auth/google, GET /api/auth/me, POST /api/auth/logout')
b('chat.js — GET /api/conversations, POST /api/conversations, GET /api/conversations/:id, DELETE /api/conversations/:id, POST /api/chat')

h('Step 4: Write the system prompt', 2)
p('The system prompt is ~600 tokens of instructions that tell GPT-4o-mini HOW to behave. It defines allowed topics, rejected topics, response style, mood detection format, and crisis protocol.')

h('Step 5: Build the frontend', 2)
p('Three files: index.html (structure), style.css (design), app.js (logic). No React, no frameworks — pure vanilla JavaScript for maximum control and simplicity.')

h('Step 6: Connect everything', 2)
p('server.js connects all pieces: MongoDB connection → session setup → Passport strategies → routes → static file serving → start listening on port 4000.')
doc.add_page_break()

# ============ 4 ============
h('4. Backend Deep Dive')

h('4.1 server.js — The Main Server', 2)
p('This file does 5 things:')
b('1. Loads environment variables with dotenv')
b('2. Sets up Express with JSON parsing (20MB limit for file uploads)')
b('3. Configures sessions stored in MongoDB via connect-mongo')
b('4. Initializes Passport with Local Strategy (email/password) and Google Strategy')
b('5. Mounts routes: /api/auth → auth.js, /api → chat.js')
b('6. Serves frontend files as static assets')
b('7. Connects to MongoDB and starts listening on PORT')

h('4.2 models/User.js — User Schema', 2)
p('Fields: email (unique, required), password (optional — Google users don\'t have one), displayName, googleId, isPremium, createdAt')
p('Special feature: pre-save hook that automatically hashes password with bcrypt (12 salt rounds) before saving. The comparePassword method uses bcrypt.compare to verify login.')

h('4.3 models/Conversation.js — Chat History', 2)
p('Each conversation has a userId, title, array of messages (role: user/assistant, content, timestamp), and lastMood. The compound index (userId + updatedAt) makes queries fast.')

h('4.4 models/ChatUsage.js — Daily Limits', 2)
p('Simple counter: visitorId + date + count. The compound unique index prevents duplicates. findOneAndUpdate with $inc atomically increments the count.')

h('4.5 routes/chat.js — The Core Logic', 2)
p('POST /api/chat flow:')
b('1. Get user ID (from session if logged in, or x-user-id header if guest)')
b('2. Check tier (anonymous/free/premium) and daily usage')
b('3. If limit reached → return limit message')
b('4. Parse file if present (image → send as image_url to OpenAI, PDF → extract text with pdf-parse)')
b('5. Build OpenAI messages: system prompt + last 20 messages from history + new message')
b('6. Call OpenAI Chat Completions API (model: gpt-4o-mini, temp: 0.8, max_tokens: 300)')
b('7. Parse {{MOOD:emotion}} tag from response')
b('8. Save user message + AI response to MongoDB conversation')
b('9. Auto-generate title from first message if new conversation')
b('10. Return reply + mood + remaining count to frontend')
doc.add_page_break()

# ============ 5 ============
h('5. Frontend Deep Dive')

h('5.1 index.html — Structure', 2)
b('Aurora background: 4 blurred div orbs animated with CSS keyframes')
b('Sidebar: logo, "New Chat" button, conversation list, usage bar, user section')
b('Main area: header with mood ring, messages area, input area with file upload')
b('Template element: <template id="welcomeScreenTpl"> for reusable welcome screen')

h('5.2 style.css — The Cosmic Aurora Design', 2)
p('Key design techniques:')
b('CSS Custom Properties (variables) — all colors defined in :root for easy theming')
b('Aurora effect — 4 large blurred circles with radial-gradient, animated position with @keyframes')
b('Glassmorphism — backdrop-filter: blur(24px) + semi-transparent rgba backgrounds')
b('Animated input border — @property CSS registered property for gradient angle rotation')
b('Breathing circle — scale animation on a circle border that expands/contracts over 6 seconds')
b('Mood colors — 14 different colors mapped to emotional states')
b('Custom scrollbar — styled with ::-webkit-scrollbar for Chrome/Edge')

h('5.3 app.js — Frontend Logic', 2)
p('Self-contained IIFE (Immediately Invoked Function Expression) pattern:')
b('State object — tracks userId, conversations, activeConvId, typing status, selected file, auth state, tier, remaining messages')
b('init() — grabs all DOM elements, attaches event listeners, checks auth, loads conversations')
b('checkAuth() — calls GET /api/auth/me to check if user is logged in')
b('fetchStatus() — calls GET /api/chat-status to get usage limits')
b('createNewChat() — POST /api/conversations, shows welcome screen in chat')
b('switchChat() — GET /api/conversations/:id, renders messages')
b('sendMessage() — builds payload, handles file attachment, calls POST /api/chat, renders response')
b('Mood update — changes color of mood ring in header + sidebar based on AI response')
b('Welcome chips — preset messages that users can click to start conversation quickly')
doc.add_page_break()

# ============ 6 ============
h('6. The System Prompt — Heart of the AI')
p('The system prompt is the MOST important part of this project. It\'s what makes GPT-4o-mini behave like a mental health companion instead of a generic chatbot.')

h('Key parts of our system prompt:', 2)
b('PERSONALITY: "Think of yourself as a caring, emotionally intelligent best friend"')
b('RESPONSE STYLE: "Keep replies SHORT — 2-4 sentences. Like texting a friend"')
b('FOLLOW-UP QUESTIONS: "Ask what triggered that feeling? How long have you felt this way?"')
b('VALIDATION FIRST: "Validate feelings FIRST before suggesting anything"')
b('DOMAIN LOCKING: List of allowed topics + casual rejection for off-topic')
b('CRISIS SAFETY: ONLY provide helpline numbers for DIRECT self-harm intent')
b('MOOD TAG: AI appends {{MOOD:emotion}} to every response — parsed and hidden by backend')

p('WHY this approach? Because OpenAI\'s API is stateless — GPT-4o-mini doesn\'t "remember" anything between requests. The system prompt is sent with EVERY request to tell the AI how to behave. It\'s like giving instructions to a very smart person every time they pick up the phone.')
doc.add_page_break()

# ============ 7 ============
h('7. How Mood Detection Works')
p('This is a clever trick we designed:')
b('1. System prompt tells AI: "At the end of every response, add {{MOOD:sad}} or whatever emotion you detect"')
b('2. AI generates response like: "That sounds really tough... {{MOOD:stressed}}"')
b('3. Backend uses regex to extract the mood: reply.match(/\\{\\{MOOD:(\\w+)\\}\\}/)')
b('4. Backend strips the tag from the reply before sending to frontend')
b('5. Frontend receives clean reply + mood separately')
b('6. Frontend updates mood ring color using the MOOD_COLORS map')
b('7. Mood is saved to the Conversation document in MongoDB')

p('14 mood states: happy, calm, grateful, hopeful, neutral, worried, anxious, sad, lonely, angry, stressed, overwhelmed, depressed, crisis')
p('Each has a unique color — gold for happy, cyan for calm, red for crisis, etc.')
doc.add_page_break()

# ============ 8 ============
h('8. Authentication System')

h('How Google OAuth works:', 2)
b('1. User clicks "Continue with Google" → redirects to /api/auth/google')
b('2. Passport redirects to Google\'s consent screen')
b('3. User grants permission → Google redirects back to /api/auth/google/callback with a code')
b('4. Passport exchanges code for user profile (email, name, Google ID)')
b('5. We check: does a user with this Google ID exist? If yes, log in. If no, create new user.')
b('6. Session is created and stored in MongoDB via connect-mongo')

h('How Email/Password works:', 2)
b('1. Signup: POST /api/auth/signup → hash password with bcrypt → save to MongoDB → auto-login')
b('2. Login: POST /api/auth/login → Passport Local Strategy → find user → bcrypt.compare → create session')

h('How Guest access works:', 2)
b('No login needed. Frontend generates a random UUID and stores in localStorage. This UUID is sent as x-user-id header with every request. Backend uses it to track conversations and usage.')
doc.add_page_break()

# ============ 9 ============
h('9. Usage Limits System')
b('Guest (no login): 5 messages per day')
b('Free (signed up): 20 messages per day')
b('Premium (₹299/month): 67 messages per day')

h('How it works technically:', 2)
b('1. getUserTier(req) checks: is user authenticated? If yes, is isPremium true?')
b('2. getUsage(visitorId) queries ChatUsage for today\'s date + this user')
b('3. If used >= limit → return a limit-reached message instead of calling OpenAI')
b('4. After successful AI response → incrementUsage() uses findOneAndUpdate with $inc: {count: 1}')
b('5. Frontend updates the limit bar UI showing remaining/total messages')
b('6. Old usage records auto-expire via MongoDB TTL index (3 days)')
doc.add_page_break()

# ============ 10 ============
h('10. How to Deploy on Render')
b('1. Create a GitHub repository and push all code')
b('2. Go to render.com → New → Web Service → Connect GitHub repo')
b('3. Build Command: npm install')
b('4. Start Command: node backend/server.js')
b('5. Add Environment Variables: MONGO_URI, OPENAI_API_KEY, SESSION_SECRET, GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET')
b('6. Click Deploy — Render auto-builds and gives you a live URL')
b('7. Add the Render URL to Google Cloud Console authorized redirect URIs for OAuth')
doc.add_page_break()

# ============ 11 ============
h('11. Q&A — Basic Level')
qa_basic = [
    ('What is MindCare AI?', 'A domain-specific mental health AI chatbot that provides emotional support using GPT-4o-mini.'),
    ('Which API did you use?', 'OpenAI Chat Completions API.'),
    ('Which model?', 'GPT-4o-mini — it\'s multimodal (supports text + images) and cost-efficient.'),
    ('What is the domain?', 'Mental health & wellness — stress, anxiety, depression, sleep, mindfulness, breathing exercises, etc.'),
    ('Is it trained from scratch?', 'No. We use prompt engineering — a carefully written system prompt that tells GPT-4o-mini how to behave.'),
    ('What language is it written in?', 'JavaScript — Node.js for backend, Vanilla JS for frontend.'),
    ('What database do you use?', 'MongoDB Atlas (cloud-hosted). We use Mongoose ODM to interact with it.'),
    ('What is the tech stack?', 'Node.js, Express, MongoDB, OpenAI API, Passport.js, HTML/CSS/JS.'),
    ('Where is it deployed?', 'Render.com — it auto-deploys from GitHub.'),
    ('What is prompt engineering?', 'Writing instructions (system prompt) that control how an AI model behaves without changing the model itself.'),
    ('What is a system prompt?', 'A hidden instruction sent with every API request that defines the AI\'s personality, rules, and boundaries.'),
    ('How does the chatbot remember conversation?', 'We store messages in MongoDB and send the last 20 messages as context with each new request.'),
    ('What is domain locking?', 'The AI only responds to mental health topics and rejects everything else (coding, sports, politics, etc.).'),
    ('What is the temperature setting?', '0.8 — controls randomness. Higher = more creative/warm, lower = more precise/clinical.'),
    ('What are max_tokens?', '300 — limits response length. Keeps replies short and conversational.'),
]
for q, a in qa_basic:
    pp = doc.add_paragraph()
    rq = pp.add_run(f'Q: {q}'); rq.bold = True; rq.font.color.rgb = PURPLE
    pa = doc.add_paragraph(f'A: {a}')
    pa.paragraph_format.space_after = Pt(8)
doc.add_page_break()

# ============ 12 ============
h('12. Q&A — Intermediate Level')
qa_mid = [
    ('How does mood detection work?', 'The system prompt instructs the AI to append {{MOOD:emotion}} to every response. The backend uses regex to extract and strip this tag, then sends the mood separately to the frontend for the color-coded UI.'),
    ('How does file upload work?', 'Frontend converts file to Base64 using FileReader API. For images, we send it as image_url content to GPT-4o-mini Vision. For PDFs, we use pdf-parse library to extract text and inject it into the prompt.'),
    ('How does authentication work?', 'Passport.js with two strategies: Local (email + bcrypt password) and Google OAuth 2.0. Sessions are stored in MongoDB using connect-mongo.'),
    ('Why MongoDB instead of SQL?', 'MongoDB stores conversations as flexible JSON documents with nested message arrays. This is much more natural than JOIN-heavy SQL tables for chat data.'),
    ('How do usage limits work?', 'ChatUsage collection with compound index (visitorId + date). We use findOneAndUpdate with $inc to atomically increment the counter. TTL index auto-deletes old records.'),
    ('Why GPT-4o-mini instead of GPT-4?', 'GPT-4o-mini is 10x cheaper, supports Vision (image analysis), has fast response times, and is perfectly capable for our use case.'),
    ('What is the IIFE pattern in app.js?', 'Immediately Invoked Function Expression — wraps all code in (function(){...})() to avoid polluting the global scope. All variables are private.'),
    ('How does the sidebar work like ChatGPT?', 'Each conversation is a MongoDB document. Sidebar fetches all conversations sorted by updatedAt. Clicking loads that conversation\'s messages. Active conversation is highlighted.'),
    ('What is glassmorphism?', 'A design style using semi-transparent backgrounds + backdrop-filter: blur() to create a frosted glass effect.'),
    ('How do you prevent off-topic responses?', 'The system prompt has strict rules listing forbidden topics and a template rejection message. The AI follows these instructions consistently.'),
    ('What happens during crisis detection?', 'If the user expresses direct self-harm intent ("I want to die"), the system prompt instructs the AI to provide helpline numbers. But for general sadness, it just listens and supports.'),
    ('How does the breathing circle animation work?', 'CSS @keyframes that scales a circle from 0.7 to 1.0 over 6 seconds with opacity changes, creating a breathing-in/breathing-out visual effect.'),
    ('What is connect-mongo?', 'A session store that saves Express sessions in MongoDB instead of server memory. This means sessions persist even if the server restarts.'),
    ('How do you handle the OpenAI API errors?', 'We check response.ok after the fetch call. If the API returns an error (rate limit, invalid key, etc.), we return a friendly fallback message instead of crashing.'),
    ('Why Vanilla JS instead of React?', 'Simplicity — no build step needed, no npm bundlers, faster loading. For a single-page chatbot, vanilla JS is more than sufficient and easier to understand.'),
]
for q, a in qa_mid:
    pp = doc.add_paragraph()
    rq = pp.add_run(f'Q: {q}'); rq.bold = True; rq.font.color.rgb = PURPLE
    pa = doc.add_paragraph(f'A: {a}')
    pa.paragraph_format.space_after = Pt(8)
doc.add_page_break()

# ============ 13 ============
h('13. Q&A — Advanced Level')
qa_adv = [
    ('How is the system prompt different from fine-tuning?', 'Fine-tuning modifies the model weights with training data — it permanently changes how the model behaves. Prompt engineering sends behavioral instructions with every request — the model itself is unchanged. We use prompt engineering because fine-tuning GPT-4o-mini would require thousands of training examples and significant cost.'),
    ('How do you ensure the AI doesn\'t hallucinate or go off-topic?', 'Three layers: (1) System prompt with explicit rejection rules, (2) Domain-locked allowed topics list, (3) Temperature 0.8 which is creative but not random. In testing, the AI consistently rejects off-topic requests.'),
    ('What is the context window limitation?', 'GPT-4o-mini has a 128K token context window. We send the system prompt (~600 tokens) + last 20 messages as context. This means the AI can "remember" approximately the last 20 exchanges. Older messages are truncated.'),
    ('How would you scale this to 10,000 users?', 'Current architecture handles this well: (1) MongoDB Atlas auto-scales, (2) Express is stateless — add more Render instances, (3) Session store in MongoDB handles distributed sessions, (4) OpenAI API has high rate limits. The main bottleneck would be API costs.'),
    ('Why is the mood tag approach better than a separate API call?', 'Efficiency — one API call does both the response and mood detection. A separate call would double our API costs and add latency. The {{MOOD:tag}} approach is essentially free.'),
    ('How secure is the password storage?', 'Passwords are hashed with bcrypt using 12 salt rounds. bcrypt is deliberately slow to prevent brute-force attacks. The original password is never stored — only the hash. Even if the database is compromised, passwords cannot be reversed.'),
    ('What is the difference between req.isAuthenticated() and checking x-user-id?', 'req.isAuthenticated() is set by Passport when a user logs in via session. x-user-id is a custom header for anonymous guest tracking. The getUserId() function checks both — authenticated users get their MongoDB _id, guests get their localStorage UUID.'),
    ('How does the @property CSS hack work for the glowing input border?', 'CSS @property registers a custom property --input-glow-angle with type <angle>. This allows us to animate the angle of a linear-gradient, creating a spinning rainbow border effect that standard CSS transitions cannot achieve.'),
    ('What would you add in version 2?', 'Streaming responses (Server-Sent Events for real-time typing effect), voice input/output with Whisper API, therapist referral integration, mood analytics dashboard with charts over time, and a mobile app using React Native.'),
    ('How does the MongoDB TTL index work on ChatUsage?', 'The date field has an expireAfterSeconds index set to 259200 (3 days). MongoDB automatically deletes documents older than 3 days, keeping the collection clean without manual cleanup.'),
]
for q, a in qa_adv:
    pp = doc.add_paragraph()
    rq = pp.add_run(f'Q: {q}'); rq.bold = True; rq.font.color.rgb = PURPLE
    pa = doc.add_paragraph(f'A: {a}')
    pa.paragraph_format.space_after = Pt(8)
doc.add_page_break()

# ============ 14 ============
h('14. Quick Revision Cheat Sheet')

p('🔥 ONE-LINERS TO REMEMBER:')
b('Project: MindCare AI — Mental Health AI Chatbot')
b('API: OpenAI Chat Completions API')
b('Model: GPT-4o-mini (Vision-enabled)')
b('Backend: Node.js + Express')
b('Database: MongoDB Atlas + Mongoose')
b('Auth: Passport.js (Google OAuth + Local)')
b('Password: bcryptjs (12 rounds)')
b('Sessions: express-session + connect-mongo')
b('PDF parsing: pdf-parse library')
b('Frontend: Vanilla HTML + CSS + JS (NO React)')
b('Design: Cosmic Aurora theme + Glassmorphism')
b('Mood detection: {{MOOD:emotion}} tag in AI response')
b('Temperature: 0.8 (warm & natural)')
b('Max tokens: 300 (short, chat-like replies)')
b('Context: Last 20 messages sent with each request')
b('Limits: Guest 5 | Free 20 | Premium 67 msgs/day')
b('Deployment: Render.com (auto-deploy from GitHub)')

doc.add_paragraph()
p('⚡ KEY CONCEPTS:')
b('Prompt Engineering = controlling AI via instructions, NOT training')
b('System Prompt = hidden instructions sent with every API call')
b('Domain Locking = restricting AI to specific topics only')
b('Glassmorphism = frosted glass UI effect using backdrop-filter: blur()')
b('IIFE = (function(){...})() pattern to avoid global scope pollution')
b('bcrypt = one-way password hashing algorithm (cannot be reversed)')
b('OAuth 2.0 = standard for "Login with Google/Facebook" flows')
b('ODM = Object Document Mapper (Mongoose maps JS objects to MongoDB documents)')
b('TTL Index = MongoDB auto-deletes documents after specified time')

out = r'C:\Users\prave\Desktop\MindCare_AI_Complete_Study_Guide.docx'
doc.save(out)
print(f'Study guide saved: {out}')
