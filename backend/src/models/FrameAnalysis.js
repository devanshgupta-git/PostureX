const mongoose = require("mongoose");

const frameAnalysisSchema = new mongoose.Schema(
  {
    sessionId: {
      type: mongoose.Schema.Types.ObjectId,
      ref: "Session",
      required: true
    },
    timestamp: {
      type: Number, // seconds
      required: true
    },
    pose: String,
    accuracy: Number,
    wrongJoints: [String],
    angleErrors: Object
  },
  { timestamps: true }
);

module.exports = mongoose.model("FrameAnalysis", frameAnalysisSchema);
