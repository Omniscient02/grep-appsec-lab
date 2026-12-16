import base64
import os
import pickle
import subprocess

import requests
from flask import Blueprint, request, jsonify

from db import get_db
from utils.decorators import login_required, admin_required

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin/users")
@login_required
@admin_required
def list_users():
    cursor = get_db().cursor()
    cursor.execute("SELECT id, username, role FROM users")
    return jsonify(cursor.fetchall())


@admin_bp.route("/admin/ping")
@login_required
@admin_required
def ping_host():
    host = request.args.get("host")
    output = os.popen("ping -c 1 " + host).read()
    return output


@admin_bp.route("/admin/disk")
@login_required
@admin_required
def disk_usage():
    # Аргументы заданы списком и не зависят от пользователя
    result = subprocess.run(["df", "-h"], capture_output=True, text=True)
    return result.stdout


@admin_bp.route("/admin/export")
def export_users():
    cursor = get_db().cursor()
    cursor.execute("SELECT id, username, email, phone FROM users")
    return jsonify(cursor.fetchall())


@admin_bp.route("/admin/settings/import", methods=["POST"])
@login_required
@admin_required
def import_settings():
    raw = base64.b64decode(request.form["data"])
    settings = pickle.loads(raw)
    return jsonify(settings)


@admin_bp.route("/admin/rates/refresh", methods=["POST"])
@login_required
@admin_required
def refresh_rates():
    # FIXME: сертификат партнёра просрочен, временно отключили проверку
    response = requests.get("https://rates.partner.example/api", verify=False, timeout=5)
    return jsonify(response.json())


@admin_bp.route("/admin/preview")
@login_required
@admin_required
def preview_url():
    url = request.args.get("url")
    return requests.get(url, timeout=5).text
