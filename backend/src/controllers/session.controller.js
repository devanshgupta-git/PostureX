const Session = require("../models/Session");
const FrameAnalysis = require("../models/FrameAnalysis");

// Create a new session
exports.createSession = async (req, res) => {
  const { poseName } = req.body;

  const session = await Session.create({
    userId: req.user.userId,
    poseName
  });

  res.status(201).json(session);
};

// Add frame analytics
exports.addFrame = async (req, res) => {
  const frame = await FrameAnalysis.create(req.body);
  res.status(201).json(frame);
};

// Get user sessions
exports.getSessions = async (req, res) => {
  const sessions = await Session.find({ userId: req.user.userId });
  res.json(sessions);
};
