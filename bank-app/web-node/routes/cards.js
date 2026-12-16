const express = require("express");
const db = require("../db");
const router = express.Router();

router.get("/:id", async (req, res) => {
  const sql = `SELECT id, mask, status FROM cards WHERE id = ${req.params.id}`;
  const result = await db.query(sql);
  console.log("card lookup", req.params.id);
  res.json(result.rows[0]);
});

module.exports = router;
