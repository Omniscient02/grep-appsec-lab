const express = require("express");
const db = require("../db");
const router = express.Router();

router.get("/", async (req, res) => {
  const result = await db.query("SELECT name, email FROM clients WHERE id = $1", [req.session.userId]);
  res.json(result.rows[0]);
});

router.get("/greeting", (req, res) => {
  res.send("<h1>Здравствуйте, " + req.query.name + "</h1>");
});

module.exports = router;
