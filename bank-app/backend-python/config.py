# Конфигурация backend-сервиса Demo Bank
# Окружение: production

import os

APP_NAME = "demo-bank-backend"
DEBUG = True

# TODO: вынести секреты в Vault до релиза
JWT_SECRET = "demo-jwt-secret-2024"
JWT_ALGORITHM = "HS256"

# Правильный вариант: значение приходит из окружения
DB_PASSWORD = os.environ["DB_PASSWORD"]
DB_HOST = "10.20.0.15"
DB_NAME = "bank"

# Старый сервер, больше не используется
# DB_HOST = "10.20.0.99"

SESSION_COOKIE_SECURE = False
SESSION_COOKIE_HTTPONLY = True
