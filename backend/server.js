require('dotenv').config();
const express = require('express');
const mongoose = require('mongoose');
const session = require('express-session');
const MongoStore = require('connect-mongo');
const passport = require('passport');
const LocalStrategy = require('passport-local').Strategy;
const GoogleStrategy = require('passport-google-oauth20').Strategy;
const path = require('path');
const User = require('./models/User');

const app = express();
const PORT = process.env.PORT || 4000;

// Middleware
app.use(express.json({ limit: '20mb' }));
app.use(express.urlencoded({ extended: true, limit: '20mb' }));

// Session
app.use(session({
    secret: process.env.SESSION_SECRET || 'mindcare_secret',
    resave: false,
    saveUninitialized: false,
    store: MongoStore.create({ mongoUrl: process.env.MONGO_URI }),
    cookie: { maxAge: 7 * 24 * 60 * 60 * 1000, sameSite: 'lax' }
}));

// Passport
app.use(passport.initialize());
app.use(passport.session());

passport.serializeUser((user, done) => done(null, user._id));
passport.deserializeUser(async (id, done) => {
    try { const u = await User.findById(id); done(null, u); }
    catch (e) { done(e); }
});

// Local Strategy
passport.use(new LocalStrategy({ usernameField: 'email' }, async (email, password, done) => {
    try {
        const user = await User.findOne({ email: email.toLowerCase() });
        if (!user) return done(null, false, { message: 'No account found with this email' });
        if (!user.password) return done(null, false, { message: 'Please use Google login for this account' });
        const valid = await user.comparePassword(password);
        if (!valid) return done(null, false, { message: 'Incorrect password' });
        return done(null, user);
    } catch (e) { return done(e); }
}));

// Google Strategy
if (process.env.GOOGLE_CLIENT_ID) {
    const callbackURL = process.env.RENDER_EXTERNAL_URL
        ? process.env.RENDER_EXTERNAL_URL + '/api/auth/google/callback'
        : `http://localhost:${PORT}/api/auth/google/callback`;

    passport.use(new GoogleStrategy({
        clientID: process.env.GOOGLE_CLIENT_ID,
        clientSecret: process.env.GOOGLE_CLIENT_SECRET,
        callbackURL
    }, async (accessToken, refreshToken, profile, done) => {
        try {
            let user = await User.findOne({ googleId: profile.id });
            if (!user) {
                user = await User.findOne({ email: profile.emails[0].value });
                if (user) { user.googleId = profile.id; await user.save(); }
                else {
                    user = new User({
                        googleId: profile.id,
                        email: profile.emails[0].value,
                        displayName: profile.displayName
                    });
                    await user.save();
                }
            }
            done(null, user);
        } catch (e) { done(e); }
    }));
}

// Serve frontend
app.use(express.static(path.join(__dirname, '..', 'frontend')));

// API routes
app.use('/api/auth', require('./routes/auth'));
app.use('/api', require('./routes/chat'));

// Fallback
app.get('*', (req, res) => {
    res.sendFile(path.join(__dirname, '..', 'frontend', 'index.html'));
});

// Connect and start
mongoose.connect(process.env.MONGO_URI)
    .then(() => {
        console.log('✅ MongoDB connected (mindcare_ai)');
        app.listen(PORT, () => console.log(`🧠 MindCare AI running at http://localhost:${PORT}`));
    })
    .catch(err => { console.error('❌ MongoDB error:', err.message); process.exit(1); });
