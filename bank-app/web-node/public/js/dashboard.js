// Личный кабинет: сообщения и поиск

function showMessage(text) {
  // Безопасно: браузер выводит строку как текст
  document.getElementById("message").textContent = text;
}

function showSearchTitle() {
  const params = new URLSearchParams(window.location.search);
  document.getElementById("title").innerHTML = "Результаты: " + params.get("q");
}

function clearList() {
  // Значение постоянное, данных пользователя здесь нет
  document.getElementById("list").innerHTML = "";
}

function saveSession(token) {
  localStorage.setItem("access_token", token);
}
