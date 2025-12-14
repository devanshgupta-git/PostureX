const express = require("express");
const router = express.Router();
const auth = require("../middlewares/auth.middleware");
const controller = require("../controllers/session.controller");

router.post("/", auth, controller.createSession);
router.post("/frame", auth, controller.addFrame);
router.get("/", auth, controller.getSessions);

module.exports = router;
