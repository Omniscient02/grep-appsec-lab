# Шпаргалка по grep

## Флаги

| Флаг | Что делает |
|---|---|
| `-r` | ищет во всех файлах папки |
| `-n` | показывает номер строки |
| `-i` | не различает регистр |
| `-w` | ищет слово целиком |
| `-E` | включает расширенные regex |
| `-F` | ищет текст буквально, без regex |
| `-v` | показывает строки без совпадения |
| `-c` | считает строки с совпадением в каждом файле |
| `-l` / `-L` | имена файлов с совпадением / без него |
| `-o` | печатает только совпавшую часть |
| `-h` | убирает имя файла из вывода |
| `-A 3` / `-B 3` / `-C 3` | строки после / до / с обеих сторон |
| `-I` | пропускает бинарные файлы |
| `--include='*.py'` | только такие файлы |
| `--exclude-dir=node_modules` | пропустить папку |

## Regex с флагом `-E`

| Запись | Значение |
|---|---|
| `.` | любой символ |
| `\.` | обычная точка |
| `^` и `$` | начало и конец строки |
| `*`, `+`, `?` | ноль и больше, один и больше, ноль или один |
| `{16}` | ровно 16 раз |
| `[A-Z0-9]` | один символ из набора |
| `[^ ]` | любой символ, кроме пробела |
| `(a\|b)` | a или b (в команде пиши просто вертикальную черту) |
| `\b` | граница слова |

Шаблон бери в одинарные кавычки: иначе оболочка может изменить `$`, `!` и `\`.

## Шаблоны для ревью

Запускай из `bank-app`. Каждый шаблон даёт кандидатов, которых нужно проверить.

```bash
# Секреты
grep -rnIiE '(password|passwd|secret|token|api_?key) *[=:]' . --exclude-dir=node_modules
grep -rnE 'AKIA[0-9A-Z]{16}' .
grep -rnE '://[^:/ ]+:[^@ ]+@' . --exclude-dir=logs

# Откуда приходят данные пользователя
grep -rnE 'request\.(args|form|data|json)' --include='*.py' .
grep -rnE 'req\.(query|body|params|headers)' --include='*.js' . --exclude-dir=node_modules
grep -rnE '\$_(GET|POST|REQUEST|COOKIE|FILES)' --include='*.php' .

# Опасные вызовы
grep -rnE 'os\.(system|popen)|subprocess|pickle\.loads?|yaml\.load|\beval\(' --include='*.py' .
grep -rnE '\b(eval|exec)\(|innerHTML|document\.write' --include='*.js' . --exclude-dir=node_modules
grep -rnE 'createStatement|Runtime\.getRuntime|ObjectInputStream' --include='*.java' .
```

## Логи

```bash
# Сколько запросов с каждого IP
grep -oE '^[0-9.]+' logs/access.log | sort | uniq -c | sort -rn | head

# Две проверки подряд: нужный путь, но не код 200
grep 'POST /login' logs/access.log | grep -v '" 200 '
```
