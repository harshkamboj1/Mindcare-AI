const express = require('express');
const router = express.Router();
const passport = require('passport');
const User = require('../models/User');

// POST /api/auth/signup
router.post('/signup', async (req, res) => {
    try {
        const { email, password, name } = req.body;
        if (!email || !password) return res.status(400).json({ error: 'Email and password required' });
        if (password.length < 6) return res.status(400).json({ error: 'Password must be at least 6 characters' });

        const existing = await User.findOne({ email: email.toLowerCase() });
        if (existing) return res.status(400).json({ error: 'Email already registered' });

        const user = new User({ email: email.toLowerCase(), password, displayName: name || email.split('@')[0] });
        await user.save();

        req.login(user, err => {
            if (err) return res.status(500).json({ error: 'Login failed after signup' });
            res.json({ success: true, user: { id: user._id, email: user.email, displayName: user.displayName, isPremium: user.isPremium } });
        });
    } catch (err) {
        console.error('Signup error:', err.message);
        res.status(500).json({ error: 'Server error' });
    }
});

// POST /api/auth/login
router.post('/login', (req, res, next) => {
    passport.authenticate('local', (err, user, info) => {
        if (err) return res.status(500).json({ error: 'Server error' });
        if (!user) return res.status(401).json({ error: info?.message || 'Invalid credentials' });
        req.login(user, err => {
            if (err) return res.status(500).json({ error: 'Login failed' });
            res.json({ success: true, user: { id: user._id, email: user.email, displayName: user.displayName, isPremium: user.isPremium } });
        });
    })(req, res, next);
});

// GET /api/auth/google
router.get('/google', passport.authenticate('google', { scope: ['profile', 'email'] }));

// GET /api/auth/google/callback
router.get('/google/callback', passport.authenticate('google', { failureRedirect: '/login.html' }), (req, res) => {
    res.redirect('/');
});

// GET /api/auth/me
router.get('/me', (req, res) => {
    if (req.isAuthenticated && req.isAuthenticated()) {
        return res.json({ loggedIn: true, user: { id: req.user._id, email: req.user.email, displayName: req.user.displayName, isPremium: req.user.isPremium } });
    }
    res.json({ loggedIn: false });
});

// POST /api/auth/logout
router.post('/logout', (req, res) => {
    req.logout(() => { res.json({ success: true }); });
});

module.exports = router;
