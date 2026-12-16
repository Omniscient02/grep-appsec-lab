const express = require("express");
const session = require("express-session");
const profile = require("./routes/profile");
const tools = require("./routes/tools");
const cards = require("./routes/cards");

const app = express();

app.use(express.json());
app.use((req, res, next) => {
  res.header("Access-Control-Allow-Origin", req.headers.origin);
  res.header("Access-Control-Allow-Credentials", "true");
  next();
});

app.use(session({
  secret: process.env.SESSION_SECRET,
  cookie: { httpOnly: true, secure: true },
}));

app.use("/profile", profile);
app.use("/tools", tools);
app.use("/cards", cards);

// TODO: добавить rate limit на /login
app.listen(3000);
