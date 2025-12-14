const mongoose = require("mongoose");

const sessionSchema = new mongoose.Schema(
  {
    userId: {
      type: mongoose.Schema.Types.ObjectId,
      ref: "User",
      required: true
    },
    poseName: {
      type: String,
      required: true
    },
    averageAccuracy: {
      type: Number,
      default: 0
    },
    duration: {
      type: Number // seconds
    }
  },
  { timestamps: true }
);

module.exports = mongoose.model("Session", sessionSchema);
