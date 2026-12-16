<?php
include "login.php";

$q = $_GET["q"];
$result = mysqli_query($conn, "SELECT title, body FROM news WHERE title LIKE '%$q%'");

echo "<h2>Вы искали: " . $_GET["q"] . "</h2>";

while ($row = mysqli_fetch_assoc($result)) {
    echo "<p>" . htmlspecialchars($row["title"]) . "</p>";
}
