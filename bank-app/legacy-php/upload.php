<?php
$name = $_FILES["doc"]["name"];
move_uploaded_file($_FILES["doc"]["tmp_name"], "uploads/" . $name);
echo "Файл загружен: " . htmlspecialchars($name);
