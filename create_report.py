from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import datetime

doc = Document()
style = doc.styles['Normal']
font = style.font; font.name = 'Calibri'; font.size = Pt(11); font.color.rgb = RGBColor(0x22, 0x22, 0x22)

def h(text, level=1):
    heading = doc.add_heading(text, level=level)
    for run in heading.runs:
        run.font.color.rgb = RGBColor(0x7C, 0x3A, 0xED)

def para(text):
    p = doc.add_paragraph(text)
    p.paragraph_format.space_after = Pt(6)
    return p

def bullet(text):
    p = doc.add_paragraph(text, style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    return p

def tbl(data):
    table = doc.add_table(rows=len(data), cols=len(data[0]))
    table.style = 'Light Shading Accent 1'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(data):
        for j, cell in enumerate(row):
            table.rows[i].cells[j].text = cell
            for p in table.rows[i].cells[j].paragraphs:
                p.paragraph_format.space_after = Pt(2)
                for r in p.runs:
                    r.font.size = Pt(9.5)
                    if i == 0: r.font.bold = True
    doc.add_paragraph()

# ============ COVER PAGE ============
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Lovely Professional University'); r.bold = True; r.font.size = Pt(16); r.font.color.rgb = RGBColor(0x7C, 0x3A, 0xED)
p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p2.add_run('School of Computer Science and Engineering'); r2.font.size = Pt(13)
doc.add_paragraph()
p3 = doc.add_paragraph(); p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
r3 = p3.add_run('INT428 — Project-Based Assessment'); r3.bold = True; r3.font.size = Pt(14); r3.font.color.rgb = RGBColor(0x7C, 0x3A, 0xED)
doc.add_paragraph()
p4 = doc.add_paragraph(); p4.alignment = WD_ALIGN_PARAGRAPH.CENTER
r4 = p4.add_run('MindCare AI'); r4.bold = True; r4.font.size = Pt(26); r4.font.color.rgb = RGBColor(0x7C, 0x3A, 0xED)
p5 = doc.add_paragraph(); p5.alignment = WD_ALIGN_PARAGRAPH.CENTER
r5 = p5.add_run('Domain-Specific Mental Health & Wellness AI Chatbot'); r5.font.size = Pt(13); r5.italic = True
doc.add_paragraph(); doc.add_paragraph()

info = [('Student Name', 'Mehakdeep Kaur'), ('Registration Number', '12406498'), ('Branch', 'Computer Science & Engineering'),
        ('Semester', '4th'), ('Faculty', 'Ms. Harjeet Kaur'), ('Date', datetime.datetime.now().strftime('%B %d, %Y'))]
table = doc.add_table(rows=len(info), cols=2)
table.style = 'Light Shading Accent 1'; table.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, (k, v) in enumerate(info):
    table.rows[i].cells[0].text = k; table.rows[i].cells[1].text = v
    for c in range(2):
        for p in table.rows[i].cells[c].paragraphs:
            for r in p.runs: r.font.size = Pt(11)
            if c == 0:
                for r in p.runs: r.font.bold = True

doc.add_page_break()

# ============ 1. INTRODUCTION ============
h('1. Introduction')
para('This report documents the design, development, and deployment of "MindCare AI" — a domain-specific Generative AI chatbot built for the mental health & wellness domain as part of the INT428 Project-Based Assessment.')
para('MindCare AI is a web-based chatbot that leverages the OpenAI GPT-4o-mini model via the Chat Completions API to provide compassionate, empathetic responses strictly within the mental health domain. It supports multimodal inputs (text, photos, and PDFs) and assists users with emotional support, anxiety management, breathing exercises, sleep hygiene, mindfulness, journaling, and crisis detection.')
para('The chatbot features a real-time mood detection system that identifies 14 emotional states from user messages, persistent chat history with a ChatGPT-like sidebar interface, tiered daily usage limits, and Google OAuth + email authentication.')

# ============ 2. PROBLEM ============
h('2. Problem Identification & Innovation')
h('2.1 Core Problem', 2)
para('Mental health support is often expensive (₹1500-5000 per therapy session), stigmatized, and unavailable at critical moments. Existing chatbots are either generic (ChatGPT discusses any topic) or limited (meditation apps with pre-recorded audio). There is no domain-specific AI that combines empathetic conversation with safety boundaries, mood tracking, and crisis detection.')

h('2.2 Innovation & Originality', 2)
bullet('Domain-locked AI — strictly rejects all non-mental-health topics using 10 enforcement rules')
bullet('Real-time mood detection — AI detects 14 emotional states (happy, calm, anxious, sad, depressed, crisis, etc.) from user messages')
bullet('Multimodal support — users can upload photos or PDFs for contextual AI analysis via GPT-4o-mini Vision')
bullet('ChatGPT-like sidebar — multiple conversations with click-to-switch, auto-titling, and persistent MongoDB storage')
bullet('Tiered daily limits — Guest: 5 msgs/day, Free: 20/day, Premium (₹299/mo): 67/day')
bullet('Crisis detection protocol — immediate helpline numbers for suicidal/self-harm expressions')
bullet('Cosmic aurora UI — animated background with glassmorphism, breathing circle, and mood-colored indicators')

# ============ 3. MANDATORY REQUIREMENTS ============
h('3. Mandatory Requirements Fulfillment')
h('3.1 Base Requirements', 2)
tbl([['Requirement','Implementation'],
    ['Generative AI API','OpenAI Chat Completions API (GPT-4o-mini, Vision-enabled)'],
    ['Domain Specific','Mental health & wellness only — 10 enforcement rules'],
    ['Prompt Engineering','~900 token system prompt with mood detection, crisis protocol, and domain locking'],
    ['Deployed URL','Deployed on Render (auto-deploy from GitHub)']])

h('3.2 Optional Enhancements (Implemented)', 2)
tbl([['Enhancement','Implementation'],
    ['Multimodal Input','Supports image and PDF uploads for visual/document analysis'],
    ['Conversation memory','Persistent chat history in MongoDB with ChatGPT-like sidebar'],
    ['Mood Detection','14 emotional states detected in real-time with color-coded UI feedback'],
    ['Authentication','Google OAuth + Email/Password signup with Passport.js'],
    ['Usage metering','MongoDB-persisted tiered daily limits (Guest/Free/Premium)']])

# ============ 4. TOOLS ============
h('4. Tools and Technologies')
tbl([['Component','Technology'],
    ['Programming Language','JavaScript (Node.js backend + Vanilla JS frontend)'],
    ['AI API','OpenAI Chat Completions API (Vision supported)'],
    ['AI Model','GPT-4o-mini'],
    ['Backend Framework','Express.js'],
    ['Database','MongoDB Atlas (Mongoose ODM)'],
    ['Frontend','HTML5, CSS3, Vanilla JavaScript'],
    ['Authentication','Passport.js (Google OAuth + Local Strategy)'],
    ['Password Security','bcryptjs (salted hashing)'],
    ['Session Store','connect-mongo (MongoDB-backed sessions)'],
    ['File Parsing','pdf-parse (PDF text extraction)'],
    ['Hosting','Render (auto-deploy from GitHub)'],
    ['Version Control','Git + GitHub']])

# ============ 5. SYSTEM PROMPT ============
h('5. System Prompt Design')
para('The system prompt (~900 tokens) is the core intelligence layer. It defines 10 allowed topics, 10 strict behavioral rules, crisis detection protocol, and a mood detection system.')

h('5.1 Key Components', 2)
bullet('ROLE Definition: "You are MindCare AI, a compassionate mental health & wellness companion"')
bullet('10 Allowed Topics: Emotional support, anxiety, depression, mindfulness, sleep, self-care, journaling, grief, resilience, professional help')
bullet('10 Enforcement Rules: Domain locking, rejection template, no diagnosis, crisis protocol, warm tone, practical techniques, emoji usage, concise responses, image analysis, disguised off-topic detection')
bullet('Mood Detection: AI appends {{MOOD:emotion}} tag to every response, parsed by backend')
bullet('Crisis Protocol: Immediate helpline numbers (988 US, iCall India, Crisis Text Line)')

# ============ 6. ARCHITECTURE ============
h('6. System Architecture & Data Flow')
para('The chatbot follows a client-server architecture with MongoDB for persistent storage:')
bullet('1. User types a message or uploads a file in the browser')
bullet('2. Frontend sends POST /api/chat with conversation ID, message text, and optional Base64 file data')
bullet('3. Backend validates: authentication → membership tier → daily limit check')
bullet('4. Backend parses PDFs using pdf-parse and constructs OpenAI API payload')
bullet('5. OpenAI GPT-4o-mini processes the request and returns an empathetic response with {{MOOD:emotion}} tag')
bullet('6. Backend parses mood tag, saves message + response to MongoDB Conversation collection')
bullet('7. Frontend renders response with markdown formatting and updates mood indicator color')
bullet('8. Usage counter incremented, limit bar updated in real-time')

# ============ 7. MODEL CONFIG ============
h('7. Model Configuration & Behavior')
tbl([['Parameter','Value','Justification'],
    ['Model','gpt-4o-mini','Cost-efficient, supports Vision (image analysis), fast responses'],
    ['Temperature','0.75','Warm and empathetic tone — not too clinical, not too random'],
    ['Max Tokens','700','Supportive 2-4 paragraph responses with room for coping techniques'],
    ['Top-p','1.0 (default)','Temperature alone provides sufficient control']])

# ============ 8. MOOD DETECTION ============
h('8. Mood Detection System')
para('MindCare AI features a real-time mood detection system that identifies 14 emotional states:')
tbl([['Mood','UI Color','Description'],
    ['Happy','Gold (#fcd34d)','User expresses joy or positivity'],
    ['Calm','Cyan (#67e8f9)','User feels peaceful or relaxed'],
    ['Grateful','Mint (#6ee7b7)','User expresses appreciation'],
    ['Anxious','Orange (#fb923c)','User reports worry or nervousness'],
    ['Sad','Blue (#60a5fa)','User expresses sadness or grief'],
    ['Stressed','Yellow (#fbbf24)','User reports stress or pressure'],
    ['Depressed','Dark gray (#475569)','User shows signs of depression'],
    ['Crisis','Red (#ef4444)','User expresses self-harm or suicidal thoughts']])

# ============ 9. IMPLEMENTATION ============
h('9. Implementation Details')
h('9.1 Backend — routes/chat.js', 2)
bullet('Two API endpoints: GET /api/chat-status and POST /api/chat')
bullet('GET /api/conversations — list, POST — create, DELETE — remove conversations')
bullet('Tiered limit system: getUserTier() determines anonymous/free/premium access')
bullet('ChatUsage model with compound index (visitorId + date) and TTL auto-cleanup')
bullet('Mood parsing: regex extracts {{MOOD:emotion}} from AI response before sending to frontend')
bullet('pdf-parse handles Base64 PDF uploads with 3000-character text extraction limit')

h('9.2 Frontend — js/app.js', 2)
bullet('Self-contained IIFE with full state management')
bullet('Sidebar conversation list with mood-colored dots per conversation')
bullet('Welcome screen with breathing circle animation (CSS @keyframes)')
bullet('File attachment UI with inline image preview for uploaded photos')
bullet('Auto-resize textarea for multi-line input')
bullet('Mood ring indicator in header that shifts color based on detected emotion')
bullet('Template-based welcome screen that persists across new conversations')

h('9.3 Authentication — Passport.js', 2)
bullet('Local Strategy: Email + bcryptjs-hashed password')
bullet('Google OAuth 2.0 Strategy: One-click Google login')
bullet('Sessions stored in MongoDB via connect-mongo')
bullet('Guest access: UUID stored in localStorage for anonymous users')

# ============ 10. USAGE LIMITS ============
h('10. Tiered Usage Limits')
tbl([['Tier','Daily Limit','Price','Authentication'],
    ['Guest','5 messages','Free','No login required'],
    ['Free','20 messages','Free','Email or Google signup'],
    ['Premium','67 messages','₹299/month','Logged in + isPremium flag']])

# ============ 11. IMPACT ============
h('11. Societal Impact & Responsible AI')
bullet('Mental health accessibility — 24/7 AI companion available to anyone with internet')
bullet('Stigma reduction — private, anonymous support without face-to-face interaction')
bullet('Crisis safety net — automatic helpline routing for suicidal expressions')
bullet('Responsible AI — domain-locked, never diagnoses, always recommends professionals')
bullet('Cost-effective — uses GPT-4o-mini for minimal API costs while maintaining empathetic quality')
bullet('Accessibility — web-based, works on any device, no app install needed')

# ============ 12. CONCLUSION ============
h('12. Conclusion')
para('MindCare AI demonstrates the responsible application of Generative AI in the sensitive domain of mental health support. By combining GPT-4o-mini\'s multimodal capabilities with strict domain locking, real-time mood detection, and crisis safety protocols, it provides a safe, empathetic, and accessible AI companion.')
para('The project showcases advanced concepts including prompt engineering for behavioral control, mood detection via hidden tags, tiered usage management, persistent ChatGPT-like conversation history, and a premium cosmic aurora UI — making it a comprehensive, production-grade AI application.')

# ============ APPENDIX ============
h('Appendix A: Viva Q&A Checklist')
qa = [('Q1. Domain','☑ Mental Health & Wellness'),
    ('Q2. Platform Used','☑ Web Application'),
    ('Q3. Type of API Used','☑ OpenAI API'),
    ('Q4. Model Name','GPT-4o-mini'),
    ('Q5. Model Version','gpt-4o-mini (Vision-enabled)'),
    ('Q6. Contextual Memory','☑ Persistent MongoDB-backed memory with sidebar'),
    ('Q7. Data Flow','User input + file → Frontend JS → POST /api/chat → Express backend (pdf-parse) → OpenAI API → Mood parse → DB Save → Frontend'),
    ('Q8. Temperature','0.75'),
    ('Q9. Max Tokens','700'),
    ('Q10. Mood Detection','14 emotional states with color-coded UI feedback')]
tbl([['Question','Answer']] + [list(q) for q in qa])

doc.add_paragraph()
p = doc.add_paragraph(); p.add_run('Student Signature: ').bold = True; p.add_run('______________________')
p2 = doc.add_paragraph(); p2.add_run('Date: ').bold = True; p2.add_run(datetime.datetime.now().strftime('%B %d, %Y'))

out = r'C:\Users\prave\Desktop\INT428_MindCare_AI_Report_Mehakdeep.docx'
doc.save(out)
print(f'Report saved: {out}')
