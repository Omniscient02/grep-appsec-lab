const { Pool } = require("pg");

module.exports = new Pool({
  connectionString: "postgres://web_user:Winter2024-demo@10.20.0.16:5432/cards",
});
