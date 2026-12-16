<?php
// Старый личный кабинет. TODO: вывести из эксплуатации
$conn = mysqli_connect("10.20.0.17", "legacy", getenv("LEGACY_DB_PASSWORD"), "legacy");

$login = $_POST["login"];
$hash = sha1($_POST["password"]);

$stmt = $conn->prepare("SELECT id FROM clients WHERE login = ? AND pass = ?");
$stmt->bind_param("ss", $login, $hash);
$stmt->execute();
