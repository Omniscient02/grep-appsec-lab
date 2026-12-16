import logging
import random

import jwt
from flask import Blueprint, request, redirect, session

import config
from db import get_db
from utils.crypto import hash_password

auth_bp = Blueprint("auth", __name__)
log = logging.getLogger("auth")


@auth_bp.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    log.info("login attempt user=%s password=%s", username, password)

    query = "SELECT id, role FROM users WHERE username = '" + username + "' AND pass_hash = '" + hash_password(password) + "'"
    cursor = get_db().cursor()
    cursor.execute(query)
    user = cursor.fetchone()

    if user is None:
        return "Invalid credentials", 401

    session["user_id"] = user[0]
    session["role"] = user[1]
    return redirect(request.args.get("next", "/"))


@auth_bp.route("/reset-code", methods=["POST"])
def reset_code():
    # Код подтверждения для сброса пароля
    code = random.randint(100000, 999999)
    session["reset_code"] = code
    return "Code sent"


def read_token(token):
    return jwt.decode(token, options={"verify_signature": False})


def read_token_safe(token):
    return jwt.decode(token, config.JWT_SECRET, algorithms=[config.JWT_ALGORITHM])
