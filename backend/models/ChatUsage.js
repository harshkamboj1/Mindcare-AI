const mongoose = require('mongoose');

const chatUsageSchema = new mongoose.Schema({
    visitorId: { type: String, required: true },
    date: { type: String, required: true },
    count: { type: Number, default: 0 }
});

chatUsageSchema.index({ visitorId: 1, date: 1 }, { unique: true });
chatUsageSchema.index({ date: 1 }, { expireAfterSeconds: 259200 });

module.exports = mongoose.model('ChatUsage', chatUsageSchema);
