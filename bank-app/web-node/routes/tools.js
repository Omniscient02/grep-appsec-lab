const express = require("express");
const { exec, execFile } = require("child_process");
const router = express.Router();

// Калькулятор вклада: формула приходит с фронтенда
router.post("/calc", (req, res) => {
  const result = eval(req.body.formula);
  res.json({ result });
});

router.get("/convert", (req, res) => {
  exec("convert /srv/bank/img/" + req.query.file + " /tmp/out.png", (err) => {
    res.json({ ok: !err });
  });
});

router.get("/uptime", (req, res) => {
  execFile("uptime", [], (err, stdout) => res.send(stdout));
});

module.exports = router;
