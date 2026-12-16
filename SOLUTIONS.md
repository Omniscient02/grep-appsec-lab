# Разбор

Открывай после своей попытки. Твоя команда может отличаться: важен верный результат и понимание, почему он верный.


## Уровень 1. Основы

### 1. Заметки разработчиков

```bash
grep -rni "todo" backend-python | wc -l
```

**Ответ:** `3`

В коде есть и `TODO`, и `todo`, поэтому без `-i` одна строка потеряется. В таких заметках разработчики часто сами пишут, что в коде не доделана защита.

### 2. Внутренние адреса

```bash
grep -rl "10\.20\.0\." . | wc -l
```

**Ответ:** `5`

Внутренние адреса в коде показывают атакующему устройство сети. Сами по себе это низкий риск.

### 3. Ошибки сервера

```bash
grep -c '" 500 ' logs/access.log
```

**Ответ:** `57`

Простой `grep -c 500` даёт завышенный результат: он считает `/accounts/500`, `/accounts/1500` и размер ответа. Кавычка и пробелы вокруг числа привязывают поиск к нужному полю.

### 4. Только рабочие строки

```bash
grep -vcE '^[[:space:]]*(#|$)' backend-python/config.py
```

**Ответ:** `10`

`^` означает начало строки, `$` означает конец. Этот приём удобен для длинных конфигов.

### 5. Контекст находки

```bash
grep -rn -B 6 'pickle\.loads' backend-python
```

**Ответ:** `import_settings`

`pickle.loads` может выполнить код из переданных данных. Здесь данные приходят из запроса, поэтому это небезопасная десериализация (CWE-502).


## Уровень 2. Регулярные выражения и шум

### 6. Уникальные адреса

```bash
grep -rohE '10(\.[0-9]{1,3}){3}' --exclude-dir=logs . | sort -u | wc -l
```

**Ответ:** `5`

`{3}` повторяет группу три раза. Флаг `-E` включает расширенные regex, в которых скобки и `{}` не нужно экранировать.

### 7. Отсеять шум

```bash
grep -rnE '\beval\(' --include='*.js' --exclude-dir=node_modules .
```

**Ответ:** `tools.js:7`

Без исключения `node_modules` совпадений три, и два из них чужие. В реальном проекте чужих были бы тысячи. Здесь `eval` получает `req.body.formula`, то есть выполняет код из запроса (CWE-95).

### 8. Слабые хеши

```bash
grep -rlE '(md5|sha1)\(' . | xargs -n1 basename | sort | paste -sd,
```

**Ответ:** `crypto.py,login.php`

В обоих файлах быстрым хешем защищают пароли (CWE-916). Для паролей нужны Argon2id, bcrypt или scrypt. Сам по себе `md5` не всегда уязвимость: сначала проверь, что именно хешируют.

### 9. Адреса почты

```bash
grep -rohE '[A-Za-z0-9._-]+@demo-bank\.example' . | sort -u | wc -l
```

**Ответ:** `4`

Точка внутри квадратных скобок означает обычную точку. Без неё `test.user` превратился бы в `user`.


## Уровень 3. Секреты

### 10. Ключ AWS

```bash
grep -rlE 'AKIA[0-9A-Z]{16}' . | xargs -n1 basename
```

**Ответ:** `.env.production`

`grep -r` заходит и в скрытые файлы с точкой в начале имени. Сканеры секретов, например Gitleaks, работают на таких же шаблонах. Это пример из документации AWS, рабочим ключом он не является.

### 11. Пароль в строке подключения

```bash
grep -rnE '://[^:/ ]+:[^@ ]+@' --exclude-dir=logs .
```

**Ответ:** `Winter2024-demo`

Слова `password` в этой строке нет, и поиск по нему её пропустит. Поэтому секреты ищут и по словам, и по форме.

### 12. Секрет или ссылка на секрет

```bash
grep -nE '(SECRET|PASSWORD)[A-Z_]* *= *"' backend-python/config.py
```

**Ответ:** `JWT_SECRET`

`DB_PASSWORD = os.environ[...]` секрет не раскрывает, это верная практика. Кто знает `JWT_SECRET`, тот может подписать себе любой токен (CWE-798).


## Уровень 4. Уязвимости в коде

### 13. SQL-инъекции в Python

```bash
grep -rnE 'f"(SELECT|INSERT|UPDATE|DELETE)|(SELECT|INSERT|UPDATE|DELETE).*" *\+' backend-python | wc -l
```

**Ответ:** `2`

Запросы с `%s` и отдельным кортежем параметров безопасны: драйвер передаёт данные отдельно от SQL. Опасны запросы, в которых ввод становится частью строки (CWE-89).

### 14. Запуск команд

```bash
grep -rnE -B 3 'os\.(system|popen)\(' backend-python
```

**Ответ:** `ping_host`

`subprocess.run(["df", "-h"])` тоже попадает в поиск, но аргументы там постоянные, и это ложное срабатывание. В `ping_host` параметр `host` приклеивается к команде (CWE-78).

### 15. DOM XSS

```bash
grep -nE 'innerHTML *=.*\+' web-node/public/js/dashboard.js
```

**Ответ:** `10`

Присвоение пустой строки безопасно. Опасна строка, куда попадает `params.get("q")` (CWE-79). Исправление: `textContent`.

### 16. Отключённая проверка сертификата

```bash
grep -rlE 'verify=False|curl .*(-k|--insecure)' . | xargs -n1 basename | sort | paste -sd,
```

**Ответ:** `admin.py,deploy.sh`

Без проверки сертификата трафик можно подменить по пути (CWE-295). В `deploy.sh` хуже: скачанный скрипт сразу выполняется.

### 17. Забытая защита

```bash
grep -A 1 '@admin_bp\.route' backend-python/admin.py | grep 'def '
```

**Ответ:** `export_users`

Здесь мы ищем отсутствие строки. Такие ошибки контроля доступа (CWE-306) автоматические сканеры часто пропускают, поэтому их ищут вручную.

### 18. XML без защиты

```bash
grep -rl 'DocumentBuilderFactory' java-service | xargs grep -L 'disallow-doctype-decl' | xargs -n1 basename
```

**Ответ:** `PaymentXmlParser.java`

Первый grep отбирает файлы с парсером, второй оставляет файлы без защиты. Это типичный поиск XXE (CWE-611).

### 19. Пароль в логах

```bash
grep -rnE 'log\.(debug|info|warning|error)\(.*password' backend-python
```

**Ответ:** `auth.py:20`

Пароль окажется в SIEM и будет виден всем, у кого есть доступ к логам (CWE-532).

### 20. Файл из параметра

```bash
grep -rlE '(include|require)(_once)?.*\$' legacy-php | xargs -n1 basename
```

**Ответ:** `page.php`

Источник (`$_GET["page"]`) и опасный вызов (`include`) стоят на разных строках. Одна строка grep здесь даёт только кандидата, путь данных нужно проследить глазами (CWE-98).


## Уровень 5. Логи

### 21. Перебор паролей

```bash
grep 'POST /login .*" 401 ' logs/access.log | grep -oE '^[0-9.]+' | sort | uniq -c | sort -rn | head -1
```

**Ответ:** `198.51.100.77`

Цепочка `sort | uniq -c | sort -rn` считает повторы и ставит самые частые сверху.

### 22. Что было дальше

```bash
grep '^198\.51\.100\.77 ' logs/access.log | grep -v '" 401 '
```

**Ответ:** `/admin/export`

Код 302 после серии 401 означает удачный вход. Следом скачана выгрузка пользователей, та самая функция из задания 17. Она открыта и без входа, поэтому одной смены пароля недостаточно.

### 23. След сканера

```bash
grep -ci 'sqlmap' logs/access.log
```

**Ответ:** `38`

User-Agent легко подделать, поэтому его отсутствие ничего не доказывает. Надёжнее искать и сами признаки: `UNION`, `%27`, `OR 1=1`.

### 24. Удачный обход каталога

```bash
grep -E '\.\./.*" 200 ' logs/access.log
```

**Ответ:** `/etc/passwd`

Код 200 говорит, что атака, скорее всего, удалась. Уязвимое место в коде: `download_statement` в `files.py` (CWE-22).


## Финал. Список проблем

Полнота не гарантирована: нашёл что-то ещё и можешь объяснить риск, значит, находка годится.

| Файл и строка | Проблема | CWE |
|---|---|---|
| `backend-python/app.py:25` | Debug-режим Flask, доступный со всех интерфейсов | CWE-489 |
| `backend-python/auth.py:20` | Пароль в логах | CWE-532 |
| `backend-python/auth.py:22` | SQL-инъекция при входе | CWE-89 |
| `backend-python/auth.py:32` | Открытое перенаправление через `next` | CWE-601 |
| `backend-python/auth.py:38` | Предсказуемый код сброса пароля | CWE-338 |
| `backend-python/auth.py:44` | JWT читается без проверки подписи | CWE-347 |
| `backend-python/accounts.py:22` | IDOR: владелец счёта не проверяется | CWE-639 |
| `backend-python/accounts.py:31` | SQL-инъекция в поиске | CWE-89 |
| `backend-python/accounts.py:43` | Перевод с чужого счёта, нет проверки владельца и суммы | CWE-639 |
| `backend-python/admin.py:29` | Внедрение команд | CWE-78 |
| `backend-python/admin.py:43` | Выгрузка пользователей без входа | CWE-306 |
| `backend-python/admin.py:54` | Небезопасная десериализация | CWE-502 |
| `backend-python/admin.py:63` | Отключена проверка сертификата | CWE-295 |
| `backend-python/admin.py:72` | SSRF: сервер открывает любой адрес | CWE-918 |
| `backend-python/files.py:18` | Обход каталога | CWE-22 |
| `backend-python/files.py:33` | Небезопасная загрузка YAML | CWE-502 |
| `backend-python/config.py:10` | Секрет в коде | CWE-798 |
| `backend-python/config.py:21` | Cookie сессии уходит и по HTTP | CWE-614 |
| `backend-python/utils/crypto.py:6` | MD5 для паролей | CWE-916 |
| `web-node/server.js:11` | CORS разрешает любой сайт вместе с cookie | CWE-942 |
| `web-node/db.js:4` | Пароль базы в коде | CWE-798 |
| `web-node/routes/profile.js:11` | Отражённый XSS | CWE-79 |
| `web-node/routes/tools.js:7` | Выполнение кода из запроса | CWE-95 |
| `web-node/routes/tools.js:12` | Внедрение команд | CWE-78 |
| `web-node/routes/cards.js:6` | SQL-инъекция | CWE-89 |
| `web-node/public/js/dashboard.js:10` | DOM XSS | CWE-79 |
| `web-node/public/js/dashboard.js:19` | Токен в localStorage: при XSS его украдут | CWE-922 |
| `legacy-php/login.php:6` | SHA-1 для паролей | CWE-916 |
| `legacy-php/search.php:5` | SQL-инъекция | CWE-89 |
| `legacy-php/search.php:7` | Отражённый XSS | CWE-79 |
| `legacy-php/upload.php:3` | Загрузка файла любого типа | CWE-434 |
| `legacy-php/page.php:3` | Подключение файла по имени из запроса | CWE-98 |
| `java-service/…/AccountDao.java:19` | SQL-инъекция | CWE-89 |
| `java-service/…/PaymentXmlParser.java:11` | XXE | CWE-611 |
| `java-service/…/CardCipher.java:9` | Режим ECB: одинаковые блоки дают одинаковый шифртекст | CWE-327 |
| `config/.env.production:7` | Секреты в репозитории | CWE-798 |
| `config/application.yml:11` | Открыты все endpoints Actuator | CWE-200 |
| `config/nginx.conf:5` | Разрешены устаревшие TLS 1.0 и 1.1 | CWE-327 |
| `config/nginx.conf:14` | Список файлов в папке с резервными копиями | CWE-548 |
| `deploy/Dockerfile:5` | Контейнер работает от root | CWE-250 |
| `deploy/docker-compose.yml:9` | База открыта на всех интерфейсах | CWE-668 |
| `deploy/docker-compose.yml:12` | Привилегированный контейнер | CWE-250 |
| `deploy/deploy.sh:4` | Скачанный скрипт выполняется без проверки | CWE-494 |
| `deploy/deploy.sh:5` | Папка загрузок доступна на запись всем | CWE-732 |

### Ложные срабатывания

- `subprocess.run(["df", "-h"])` в `admin.py`: аргументы постоянные, оболочка не запускается.
- `innerHTML = ""` в `dashboard.js`: данных пользователя нет.
- `TEST_PASSWORD` в `tests/test_auth.py`: тестовое значение. Убедиться, что оно нигде больше не используется, всё равно стоит.
- `DB_PASSWORD = os.environ[...]` в `config.py`: секрет приходит из окружения.
- `yaml.safe_load` в `files.py`: безопасный вариант загрузки.
- `verify=False` и `"verify_signature": False` похожи, но это разные проблемы: сертификат и подпись токена.
