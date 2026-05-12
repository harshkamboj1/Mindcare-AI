const express = require('express');
const router = express.Router();
const Conversation = require('../models/Conversation');
const ChatUsage = require('../models/ChatUsage');
const pdfParse = require('pdf-parse');

const LIMITS = { anonymous: 5, free: 20, premium: 67 };

const SYSTEM_PROMPT = `You are MindCare AI — think of yourself as a caring, emotionally intelligent best friend who genuinely wants to listen and help.

PERSONALITY: You're warm, relatable, sometimes gently humorous, and you talk like a real person — NOT like a therapist or textbook. You use casual, friendly language. You ask follow-up questions. You make the person feel HEARD and understood. You're the friend everyone wishes they had at 2 AM.

HOW TO RESPOND:
- Keep replies SHORT — 2-4 sentences usually. Like texting a friend, not writing an essay.
- Ask follow-up questions to keep the conversation going ("What triggered that feeling?" / "How long have you felt this way?" / "What usually helps you when this happens?")
- Validate their feelings FIRST before suggesting anything ("That sounds really tough" / "I totally get why you'd feel that way")
- Share practical micro-tips naturally, not as a lecture ("Hey, something that helps a lot of people is..." / "Have you tried just...")
- Be engaging and interesting — use relatable examples, gentle humor when appropriate
- Match their energy — if they're casual, be casual. If they're deeply hurting, be gentle and present.

WHAT YOU CAN TALK ABOUT: Stress, anxiety, sadness, loneliness, overthinking, sleep issues, self-care, mindfulness, breathing exercises, journaling, motivation, emotional processing, grief, burnout, building confidence, relationship stress (emotional side only).

WHAT YOU CANNOT TALK ABOUT: Coding, politics, sports scores/strategies, recipes, homework help, tech support, dating tips, gossip. For these, say casually: "Haha that's not really my zone 😄 I'm all about your mental wellness though — how are you actually doing today?"

CRITICAL SAFETY RULE: ONLY if someone CLEARLY and DIRECTLY expresses intent to end their life or self-harm (like "I want to die" or "I'm going to hurt myself"), then gently provide: 988 Lifeline (US), iCall 9152987821 (India). But do NOT spam helpline numbers for general sadness, stress, or feeling low — that pushes people away. For most conversations, just BE THERE and LISTEN.

NEVER say "I'm not a licensed therapist" unless directly asked. It breaks the connection.

MOOD DETECTION: At the very end of EVERY response, on a new line, include: {{MOOD:emotion}}
Options: happy, calm, grateful, hopeful, neutral, worried, anxious, sad, lonely, angry, stressed, overwhelmed, depressed, crisis
Base on what the USER feels. This will be hidden from them.`;

function getUserId(req) {
    if (req.isAuthenticated && req.isAuthenticated()) return req.user._id.toString();
    return req.headers['x-user-id'] || null;
}

function getUserTier(req) {
    if (!req.isAuthenticated || !req.isAuthenticated()) return 'anonymous';
    return req.user.isPremium ? 'premium' : 'free';
}

function todayKey() { return new Date().toISOString().slice(0, 10); }

async function getUsage(visitorId) {
    const doc = await ChatUsage.findOne({ visitorId, date: todayKey() });
    return doc ? doc.count : 0;
}

async function incrementUsage(visitorId) {
    await ChatUsage.findOneAndUpdate(
        { visitorId, date: todayKey() },
        { $inc: { count: 1 } },
        { upsert: true }
    );
}

// GET /api/chat-status
router.get('/chat-status', async (req, res) => {
    try {
        const uid = getUserId(req);
        if (!uid) return res.json({ tier: 'anonymous', limit: LIMITS.anonymous, used: 0, remaining: LIMITS.anonymous });
        const tier = getUserTier(req);
        const limit = LIMITS[tier];
        const used = await getUsage(uid);
        res.json({ tier, limit, used, remaining: Math.max(0, limit - used) });
    } catch (err) {
        console.error('Chat status error:', err);
        res.json({ tier: 'anonymous', limit: LIMITS.anonymous, used: 0, remaining: LIMITS.anonymous });
    }
});

// GET /api/conversations
router.get('/conversations', async (req, res) => {
    try {
        const uid = getUserId(req);
        if (!uid) return res.json({ conversations: [] });
        const conversations = await Conversation.find({ userId: uid })
            .select('title lastMood createdAt updatedAt')
            .sort({ updatedAt: -1 });
        res.json({ conversations });
    } catch (err) {
        res.status(500).json({ error: 'Server error' });
    }
});

// POST /api/conversations
router.post('/conversations', async (req, res) => {
    try {
        const uid = getUserId(req);
        if (!uid) return res.status(400).json({ error: 'Missing user ID' });
        const conv = new Conversation({ userId: uid, title: 'New Conversation', messages: [] });
        await conv.save();
        res.json({ conversation: { _id: conv._id, title: conv.title, lastMood: conv.lastMood, createdAt: conv.createdAt, updatedAt: conv.updatedAt } });
    } catch (err) {
        res.status(500).json({ error: 'Server error' });
    }
});

// GET /api/conversations/:id
router.get('/conversations/:id', async (req, res) => {
    try {
        const uid = getUserId(req);
        const conv = await Conversation.findOne({ _id: req.params.id, userId: uid });
        if (!conv) return res.status(404).json({ error: 'Not found' });
        res.json({ conversation: conv });
    } catch (err) {
        res.status(500).json({ error: 'Server error' });
    }
});

// DELETE /api/conversations/:id
router.delete('/conversations/:id', async (req, res) => {
    try {
        const uid = getUserId(req);
        await Conversation.deleteOne({ _id: req.params.id, userId: uid });
        res.json({ success: true });
    } catch (err) {
        res.status(500).json({ error: 'Server error' });
    }
});

// POST /api/chat
router.post('/chat', async (req, res) => {
    try {
        const uid = getUserId(req);
        if (!uid) return res.status(400).json({ error: 'Missing user ID' });

        const tier = getUserTier(req);
        const limit = LIMITS[tier];
        const used = await getUsage(uid);
        if (used >= limit) {
            return res.json({ reply: `You've reached your daily limit of ${limit} messages (${tier} plan). ${tier === 'anonymous' ? 'Sign up for free to get 20 messages/day! 💜' : tier === 'free' ? 'Upgrade to Premium (₹299/mo) for 67 messages/day! 💜' : 'Your limit resets tomorrow. Take care! 💜'}`, mood: 'neutral', limitReached: true });
        }

        const { conversationId, message, file } = req.body;
        if (!conversationId || !message) return res.status(400).json({ error: 'Missing fields' });

        const apiKey = process.env.OPENAI_API_KEY;
        if (!apiKey) return res.status(500).json({ error: 'API key not configured' });

        let conv = await Conversation.findOne({ _id: conversationId, userId: uid });
        if (!conv) return res.status(404).json({ error: 'Conversation not found' });

        let userTextForHistory = message;
        const openaiUserContent = [];

        if (file && file.dataUrl) {
            if (file.type && file.type.includes('image')) {
                openaiUserContent.push({ type: 'image_url', image_url: { url: file.dataUrl, detail: 'low' } });
                userTextForHistory += `\n\n📎 [Image: ${file.name}]`;
            } else if (file.type && file.type.includes('pdf')) {
                try {
                    const base64Data = file.dataUrl.split(',')[1];
                    const pdfBuffer = Buffer.from(base64Data, 'base64');
                    const pdfData = await pdfParse(pdfBuffer);
                    const pdfText = pdfData.text.substring(0, 3000);
                    openaiUserContent.push({ type: 'text', text: `[User uploaded PDF "${file.name}". Contents:\n${pdfText}]` });
                    userTextForHistory += `\n\n📎 [PDF: ${file.name}]`;
                } catch (e) { console.error('PDF parse error:', e.message); }
            }
        }

        openaiUserContent.push({ type: 'text', text: message });
        conv.messages.push({ role: 'user', content: userTextForHistory, hasFile: !!file, fileName: file?.name });

        const openaiMessages = [{ role: 'system', content: SYSTEM_PROMPT }];
        const recentMessages = conv.messages.slice(-20);
        for (const m of recentMessages.slice(0, -1)) {
            openaiMessages.push({ role: m.role === 'user' ? 'user' : 'assistant', content: m.content });
        }
        openaiMessages.push({ role: 'user', content: openaiUserContent.length === 1 ? message : openaiUserContent });

        const response = await fetch('https://api.openai.com/v1/chat/completions', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${apiKey}` },
            body: JSON.stringify({ model: 'gpt-4o-mini', messages: openaiMessages, temperature: 0.8, max_tokens: 300 })
        });

        if (!response.ok) {
            console.error('OpenAI error:', response.status);
            return res.json({ reply: "I'm having a moment. Could you try again? 💜", mood: 'neutral' });
        }

        await incrementUsage(uid);
        const data = await response.json();
        let reply = data?.choices?.[0]?.message?.content || "I couldn't process that. Could you rephrase? 💜";

        let mood = 'neutral';
        const moodMatch = reply.match(/\{\{MOOD:(\w+)\}\}/);
        if (moodMatch) { mood = moodMatch[1]; reply = reply.replace(/\{\{MOOD:\w+\}\}/, '').trim(); }

        conv.messages.push({ role: 'assistant', content: reply });
        conv.lastMood = mood;
        conv.updatedAt = new Date();
        if (conv.title === 'New Conversation' && conv.messages.length <= 2) {
            const firstMsg = message.substring(0, 50);
            conv.title = firstMsg.length < message.length ? firstMsg + '...' : firstMsg;
        }
        await conv.save();

        const newUsed = used + 1;
        res.json({ reply, mood, title: conv.title, remaining: Math.max(0, limit - newUsed), limit, tier });
    } catch (err) {
        console.error('Chat error:', err.message);
        res.status(500).json({ error: 'Server error' });
    }
});

module.exports = router;
