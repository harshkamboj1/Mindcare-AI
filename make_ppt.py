from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
import datetime

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Cosmic Aurora Colors
BG = RGBColor(10, 6, 20)
ACCENT = RGBColor(167, 139, 250)
CYAN = RGBColor(103, 232, 249)
PINK = RGBColor(244, 114, 182)
WHITE = RGBColor(255, 255, 255)
LIGHT = RGBColor(200, 200, 220)
MINT = RGBColor(110, 231, 183)
GOLD = RGBColor(252, 211, 77)
DARK_CARD = RGBColor(17, 13, 33)
SUBTLE = RGBColor(148, 163, 184)
VIOLET = RGBColor(124, 58, 237)

def add_bg(slide):
    bg = slide.background; fill = bg.fill; fill.solid(); fill.fore_color.rgb = BG

def add_shape(slide, left, top, w, h, color):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = color
    s.line.fill.background(); s.shadow.inherit = False
    return s

def add_text(slide, left, top, w, h, text, size=18, color=WHITE, bold=False, align=PP_ALIGN.LEFT, font='Calibri'):
    tb = slide.shapes.add_textbox(left, top, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = text; p.alignment = align
    r = p.runs[0]; r.font.size = Pt(size); r.font.color.rgb = color; r.font.bold = bold; r.font.name = font
    return tb

def add_bullets(slide, left, top, w, h, items, size=16, color=LIGHT, icon="▸"):
    tb = slide.shapes.add_textbox(left, top, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(8)
        r = p.add_run(); r.text = f"{icon} {item}"; r.font.size = Pt(size); r.font.color.rgb = color; r.font.name = 'Calibri'
    return tb

def card(slide, left, top, w, h, title, body, title_color=ACCENT):
    add_shape(slide, left, top, w, h, DARK_CARD)
    add_text(slide, left + Inches(0.3), top + Inches(0.15), w - Inches(0.6), Inches(0.5), title, 20, title_color, True)
    if isinstance(body, list):
        add_bullets(slide, left + Inches(0.3), top + Inches(0.6), w - Inches(0.6), h - Inches(0.8), body, 14, LIGHT)
    else:
        add_text(slide, left + Inches(0.3), top + Inches(0.6), w - Inches(0.6), h - Inches(0.8), body, 14, LIGHT)

def section_slide(title, subtitle=""):
    s = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s)
    add_shape(s, Inches(0), Inches(3.2), Inches(13.333), Inches(0.06), ACCENT)
    add_text(s, Inches(0), Inches(2.0), Inches(13.333), Inches(1), title, 44, WHITE, True, PP_ALIGN.CENTER)
    if subtitle:
        add_text(s, Inches(0), Inches(3.5), Inches(13.333), Inches(0.6), subtitle, 20, SUBTLE, False, PP_ALIGN.CENTER)
    return s

def content_slide(title):
    s = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s)
    add_shape(s, Inches(0), Inches(0), Inches(13.333), Inches(1.1), DARK_CARD)
    add_text(s, Inches(0.6), Inches(0.2), Inches(12), Inches(0.7), title, 32, WHITE, True)
    add_shape(s, Inches(0.6), Inches(0.95), Inches(2.5), Inches(0.05), ACCENT)
    return s

# ===== SLIDE 1: TITLE =====
s = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s)
add_text(s, Inches(0), Inches(0.5), Inches(13.333), Inches(0.5), "INT428 — PROJECT-BASED ASSESSMENT", 18, SUBTLE, False, PP_ALIGN.CENTER)
add_text(s, Inches(0), Inches(1.5), Inches(13.333), Inches(1.2), "MindCare AI", 72, WHITE, True, PP_ALIGN.CENTER)
add_shape(s, Inches(5.5), Inches(2.7), Inches(2.3), Inches(0.06), ACCENT)
add_text(s, Inches(0), Inches(3.0), Inches(13.333), Inches(0.8), "Domain-Specific Mental Health & Wellness AI Chatbot", 26, CYAN, False, PP_ALIGN.CENTER)
add_text(s, Inches(0), Inches(4.2), Inches(13.333), Inches(0.5), "Powered by OpenAI GPT-4o-mini (Vision)  •  Built with Node.js & MongoDB", 16, SUBTLE, False, PP_ALIGN.CENTER)
info = "Mehakdeep Kaur  |  12406498  |  CSE — 4th Semester\nFaculty: Ms. Harjeet Kaur  |  Lovely Professional University"
add_text(s, Inches(0), Inches(5.5), Inches(13.333), Inches(1), info, 18, LIGHT, False, PP_ALIGN.CENTER)
add_text(s, Inches(0), Inches(6.8), Inches(13.333), Inches(0.4), datetime.datetime.now().strftime("%B %Y"), 14, SUBTLE, False, PP_ALIGN.CENTER)

# ===== SLIDE 2: AGENDA =====
s = content_slide("Presentation Agenda")
items = ["The Problem — Why mental health needs AI", "The Solution — What is MindCare AI",
    "Live Demo — See it in action", "Architecture — How it works end-to-end",
    "Prompt Engineering — Domain locking & mood detection", "Model Config — Why GPT-4o-mini & Temperature 0.75",
    "Smart Features — Limits, history, mood tracking", "Tech Stack — Tools & deployment",
    "Impact — Societal value & responsible AI", "Q&A — Ask me anything"]
for i, item in enumerate(items):
    y = Inches(1.4) + Inches(i * 0.55)
    add_text(s, Inches(1.2), y, Inches(0.6), Inches(0.45), f"{i+1:02d}", 20, ACCENT, True)
    add_text(s, Inches(2.0), y, Inches(9), Inches(0.45), item, 20, LIGHT)

# ===== SLIDE 3: PROBLEM =====
s = section_slide("THE PROBLEM", "Why does mental health need AI?")

# ===== SLIDE 4: PROBLEM DEEP DIVE =====
s = content_slide("The Problem — Real Pain Points")
card(s, Inches(0.5), Inches(1.4), Inches(3.8), Inches(2.5), "😰 For People", [
    "Stigma prevents seeking help", "Therapists cost ₹1500-5000/session",
    "No help at 2 AM panic attacks", "Long waiting lists for professionals"])
card(s, Inches(4.8), Inches(1.4), Inches(3.8), Inches(2.5), "📱 Current Apps", [
    "Generic meditation apps only", "No real conversation or empathy",
    "No mood detection or tracking", "No domain safety boundaries"])
card(s, Inches(9.1), Inches(1.4), Inches(3.8), Inches(2.5), "💡 The Gap", [
    "No domain-specific mental health AI", "Generic chatbots give dangerous advice",
    "No usage control or safety nets", "No crisis detection system"])
add_text(s, Inches(0), Inches(4.5), Inches(13.333), Inches(0.6),
    "\"What if everyone had a 24/7 AI companion that actually understands their emotions?\"",
    22, GOLD, True, PP_ALIGN.CENTER)

# ===== SLIDE 5: SOLUTION =====
s = section_slide("THE SOLUTION", "Introducing MindCare AI")

# ===== SLIDE 6: WHAT IS MINDCARE AI =====
s = content_slide("MindCare AI — What It Does")
card(s, Inches(0.5), Inches(1.4), Inches(5.8), Inches(4.8), "🧠 Core Capabilities", [
    "Emotional support & empathetic listening",
    "Anxiety & stress management techniques",
    "Breathing exercises & grounding methods",
    "Sleep hygiene & relaxation guidance",
    "Real-time mood detection from user messages",
    "Photo & PDF upload for contextual analysis",
    "Persistent chat history (like ChatGPT)",
    "Crisis detection with helpline numbers"])
card(s, Inches(6.8), Inches(1.4), Inches(6), Inches(2.2), "🔒 Domain Locked", [
    "10 strict rules — ZERO off-topic leaks",
    "Rejects coding, politics, sports, recipes",
    "Detects disguised off-topic questions",
    "Never diagnoses — recommends professionals"])
card(s, Inches(6.8), Inches(4.0), Inches(6), Inches(2.2), "⚡ Why Not Generic ChatGPT?", [
    "ChatGPT will happily discuss anything",
    "ChatGPT has no mood tracking system",
    "ChatGPT has no usage limits or auth",
    "MindCare = AI empathy + safety + structure"])

# ===== SLIDE 7: LIVE DEMO =====
s = section_slide("LIVE DEMO", "[ Open browser and demonstrate ]")

# ===== SLIDE 8: ARCHITECTURE =====
s = content_slide("System Architecture — End to End")
steps = [
    ("1", "USER", "Types message or uploads file"),
    ("2", "FRONTEND", "Sends POST /api/chat + session"),
    ("3", "AUTH", "Passport.js validates session"),
    ("4", "LIMITS", "ChatUsage — daily counter check"),
    ("5", "OPENAI", "System prompt + history → GPT-4o-mini"),
    ("6", "MOOD", "{{MOOD:emotion}} parsed from reply"),
    ("7", "SAVE", "Conversation saved to MongoDB"),
    ("8", "RENDER", "Reply + mood color shown in UI"),
]
for i, (num, label, desc) in enumerate(steps):
    x = Inches(0.4) + Inches(i * 1.58)
    add_shape(s, x, Inches(2.0), Inches(1.4), Inches(1.8), DARK_CARD)
    add_text(s, x, Inches(2.05), Inches(1.4), Inches(0.4), num, 24, ACCENT, True, PP_ALIGN.CENTER)
    add_text(s, x, Inches(2.45), Inches(1.4), Inches(0.4), label, 12, CYAN, True, PP_ALIGN.CENTER)
    add_text(s, x, Inches(2.9), Inches(1.4), Inches(0.8), desc, 10, LIGHT, False, PP_ALIGN.CENTER)
    if i < 7:
        add_text(s, x + Inches(1.4), Inches(2.5), Inches(0.2), Inches(0.4), "→", 20, ACCENT, True)
add_text(s, Inches(0), Inches(4.5), Inches(13.333), Inches(0.5),
    "Every request: Auth → Usage Limit → AI Processing → Mood Detection → DB Save", 18, GOLD, True, PP_ALIGN.CENTER)

# ===== SLIDE 9: PROMPT ENGINEERING =====
s = content_slide("Prompt Engineering — The Brain")
card(s, Inches(0.5), Inches(1.4), Inches(6), Inches(5), "📝 System Prompt (~900 tokens)", [
    "ROLE: \"You are MindCare AI, a compassionate companion\"",
    "SCOPE: 10 allowed mental health topics",
    "RULES: 10 hard enforcement rules",
    "MOOD: Auto-detect emotion via {{MOOD:emotion}} tag",
    "CRISIS: Immediate helpline numbers for self-harm",
    "FORMAT: Warm, gentle, 2-4 paragraphs max",
    "SAFETY: Never diagnose, always recommend professionals",
    "EDGE CASES: Disguised off-topic detection"])
card(s, Inches(7), Inches(1.4), Inches(5.8), Inches(2.3), "🎯 Mood Detection System", [
    "14 mood states tracked: happy → crisis",
    "AI appends {{MOOD:stressed}} to every reply",
    "Backend parses & strips tag before display",
    "Mood color updates in real-time in the UI"])
card(s, Inches(7), Inches(4.0), Inches(5.8), Inches(2.3), "🚫 Domain Locking", [
    "Rule 1: ONLY mental health topics allowed",
    "Rule 2: Standard rejection template for off-topic",
    "Rule 10: Detect disguised off-topic attempts",
    "Result: ZERO off-topic leaks in testing"])

# ===== SLIDE 10: MODEL CONFIG =====
s = content_slide("Model Configuration — Why These Choices?")
card(s, Inches(0.5), Inches(1.4), Inches(3.8), Inches(3.5), "🧠 GPT-4o-mini", [
    "WHY: Multimodal Vision capability",
    "Analyzes uploaded images contextually",
    "Cost-efficient for production use",
    "Fast response time (<2 seconds)",
    "128K context window for long history"])
card(s, Inches(4.8), Inches(1.4), Inches(3.8), Inches(3.5), "🌡️ Temperature: 0.75", [
    "WHY 0.75 specifically?",
    "0.3 = Too clinical, cold responses",
    "0.75 = Warm, empathetic, natural ✅",
    "0.95 = Too random, inconsistent ❌",
    "Perfect for emotional support style"])
card(s, Inches(9.1), Inches(1.4), Inches(3.8), Inches(3.5), "📏 Max Tokens: 700", [
    "WHY: Supportive 2-4 paragraph replies",
    "Users need comfort, not essays",
    "Room for coping technique details",
    "Keeps API costs manageable",
    "Ideal for chat-based UX"])

# ===== SLIDE 11: SMART FEATURES =====
s = content_slide("Smart Features — Beyond Basic Chat")
card(s, Inches(0.5), Inches(1.4), Inches(3.8), Inches(4.5), "📊 Tiered Usage Limits", [
    "Guest (no login) → 5 msgs/day",
    "Free (signed up) → 20 msgs/day",
    "Premium (₹299/mo) → 67 msgs/day",
    "",
    "Tracked in MongoDB (ChatUsage)",
    "Auto-resets daily",
    "Upsell prompts at limit"])
card(s, Inches(4.8), Inches(1.4), Inches(3.8), Inches(4.5), "💬 Chat History (like ChatGPT)", [
    "Multiple conversations in sidebar",
    "Click to switch between chats",
    "Auto-titled from first message",
    "Delete individual conversations",
    "Full MongoDB persistence",
    "Survives refresh & browser close",
    "Mood dot per conversation"])
card(s, Inches(9.1), Inches(1.4), Inches(3.8), Inches(4.5), "✨ Premium Features", [
    "Photo & PDF uploads (Vision AI)",
    "Breathing circle animation",
    "Real-time mood ring indicator",
    "14 mood states with unique colors",
    "Aurora animated background",
    "Glassmorphism UI design",
    "Google OAuth + Email signup",
    "Mobile responsive"])

# ===== SLIDE 12: TECH STACK =====
s = content_slide("Technology Stack")
stack = [
    ("Frontend", "HTML5, CSS3, Vanilla JS", "No framework overhead, fast loading"),
    ("Backend", "Node.js, Express, pdf-parse", "Handles file parsing & API requests"),
    ("Database", "MongoDB Atlas + Mongoose", "Cloud-hosted, stores history & limits"),
    ("AI Model", "GPT-4o-mini via OpenAI API", "Multimodal, vision-enabled, cost-efficient"),
    ("Auth", "Passport.js (Google + Email)", "Industry standard, secure sessions"),
    ("Hosting", "Render (auto-deploy)", "Free tier, GitHub integration"),
    ("Version Control", "Git + GitHub", "Full history, collaboration ready"),
]
for i, (comp, tech, why) in enumerate(stack):
    y = Inches(1.35) + Inches(i * 0.75)
    add_shape(s, Inches(0.5), y, Inches(12.3), Inches(0.65), DARK_CARD)
    add_text(s, Inches(0.8), y + Inches(0.1), Inches(2), Inches(0.45), comp, 16, ACCENT, True)
    add_text(s, Inches(3.0), y + Inches(0.1), Inches(4.5), Inches(0.45), tech, 16, WHITE, False)
    add_text(s, Inches(7.8), y + Inches(0.1), Inches(5), Inches(0.45), why, 14, SUBTLE)

# ===== SLIDE 13: WHY NOT ALTERNATIVES =====
s = content_slide("Why MindCare AI Over Alternatives?")
card(s, Inches(0.5), Inches(1.4), Inches(3.8), Inches(4.5), "❌ Generic ChatGPT", [
    "No mood detection system",
    "Will answer ANY topic",
    "No usage limits or auth",
    "No crisis detection protocol",
    "No conversation persistence",
    "No emotional UI feedback"])
card(s, Inches(4.8), Inches(1.4), Inches(3.8), Inches(4.5), "❌ Meditation Apps", [
    "No real AI conversation",
    "Pre-recorded audio only",
    "Can't understand emotions",
    "No personalized responses",
    "No file upload or analysis",
    "No real-time support"])
card(s, Inches(9.1), Inches(1.4), Inches(3.8), Inches(4.5), "✅ MindCare AI", [
    "Domain-locked LLM = best of both",
    "Real-time mood detection system",
    "Natural empathetic conversation",
    "Crisis detection with helplines",
    "Production-grade auth + limits",
    "Premium cosmic aurora UI"])

# ===== SLIDE 14: IMPACT =====
s = content_slide("Societal Impact & Responsible AI")
card(s, Inches(0.5), Inches(1.4), Inches(5.8), Inches(4.5), "🌍 Positive Impact", [
    "Democratizes mental health support — 24/7 AI companion",
    "Breaks stigma by providing private, anonymous support",
    "Crisis detection could save lives with helpline routing",
    "Works on any device — no app install needed",
    "Bridges gap between self-help and professional therapy",
    "Cost-effective — GPT-4o-mini keeps API costs minimal"])
card(s, Inches(6.8), Inches(1.4), Inches(6), Inches(4.5), "🛡️ Responsible AI Practices", [
    "Domain-locked: Cannot discuss politics, coding, etc.",
    "NEVER diagnoses — always recommends professionals",
    "Crisis protocol: Immediate helpline numbers",
    "Usage limits prevent API abuse",
    "Auth-gated with guest fallback",
    "No harmful content — safety-first approach",
    "Transparent: \"I'm not a licensed therapist\" disclaimer"])

# ===== SLIDE 15: CONCLUSION =====
s = content_slide("Key Takeaways")
takeaways = [
    "MindCare AI = Domain-specific Mental Health AI Chatbot",
    "GPT-4o-mini (Vision) with Temperature 0.75 — warm & empathetic",
    "Real-time mood detection across 14 emotional states",
    "Chat history with sidebar navigation (like ChatGPT)",
    "Tiered usage: Guest 5 | Free 20 | Premium 67 msgs/day",
    "Crisis detection with automatic helpline routing",
    "Cosmic aurora UI — not a basic chatbot widget",
]
for i, item in enumerate(takeaways):
    y = Inches(1.4) + Inches(i * 0.72)
    add_shape(s, Inches(0.5), y, Inches(12.3), Inches(0.62), DARK_CARD)
    add_text(s, Inches(0.8), y + Inches(0.1), Inches(0.5), Inches(0.42), "✅", 20, MINT, True)
    add_text(s, Inches(1.4), y + Inches(0.1), Inches(11), Inches(0.42), item, 18, LIGHT)

# ===== SLIDE 16: THANK YOU =====
s = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(s)
add_text(s, Inches(0), Inches(1.8), Inches(13.333), Inches(1.2), "Thank You!", 60, WHITE, True, PP_ALIGN.CENTER)
add_shape(s, Inches(5.8), Inches(3.0), Inches(1.7), Inches(0.06), ACCENT)
add_text(s, Inches(0), Inches(3.4), Inches(13.333), Inches(0.6), "Questions & Answers", 28, CYAN, False, PP_ALIGN.CENTER)
add_text(s, Inches(0), Inches(4.5), Inches(13.333), Inches(1.2),
    "Mehakdeep Kaur  |  12406498  |  CSE, 4th Semester\nMs. Harjeet Kaur  |  Lovely Professional University",
    16, LIGHT, False, PP_ALIGN.CENTER)

out = r'C:\Users\prave\Desktop\INT428_MindCare_AI_Presentation.pptx'
prs.save(out)
print(f'PPT saved: {out}')
