from flask import Blueprint, request, session, jsonify

from db import get_db
from utils.decorators import login_required

accounts_bp = Blueprint("accounts", __name__)


@accounts_bp.route("/accounts")
@login_required
def list_accounts():
    cursor = get_db().cursor()
    # Параметризованный запрос: данные передаются отдельно от SQL
    cursor.execute("SELECT id, balance FROM accounts WHERE owner_id = %s", (session["user_id"],))
    return jsonify(cursor.fetchall())


@accounts_bp.route("/accounts/<int:account_id>")
@login_required
def get_account(account_id):
    cursor = get_db().cursor()
    cursor.execute("SELECT id, owner_id, balance FROM accounts WHERE id = %s", (account_id,))
    return jsonify(cursor.fetchone())


@accounts_bp.route("/accounts/search")
@login_required
def search_accounts():
    name = request.args.get("name", "")
    cursor = get_db().cursor()
    cursor.execute(f"SELECT id, title FROM accounts WHERE title LIKE '%{name}%'")
    return jsonify(cursor.fetchall())


@accounts_bp.route("/transfer", methods=["POST"])
@login_required
def transfer():
    # TODO: проверить, что счёт списания принадлежит текущему пользователю
    amount = int(request.form["amount"])
    source = int(request.form["from"])
    target = int(request.form["to"])
    cursor = get_db().cursor()
    cursor.execute("UPDATE accounts SET balance = balance - %s WHERE id = %s", (amount, source))
    cursor.execute("UPDATE accounts SET balance = balance + %s WHERE id = %s", (amount, target))
    get_db().commit()
    return "OK"
