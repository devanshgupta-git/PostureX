const express = require("express");
const cors = require("cors");

const authRoutes = require("./routes/auth.routes");

const app = express();

const userRoutes = require("./routes/user.routes");

const sessionRoutes = require("./routes/session.routes");

app.use(cors());
app.use(express.json());

app.use("/api/auth", authRoutes);

app.get("/", (req, res) => {
  res.send("PostureX Backend Running");
});

app.use("/api/user", userRoutes);

app.use("/api/sessions", sessionRoutes);

module.exports = app;
