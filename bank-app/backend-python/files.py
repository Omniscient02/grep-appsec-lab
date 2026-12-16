import os

import yaml
from flask import Blueprint, request, send_file, abort
from werkzeug.utils import secure_filename

from utils.decorators import login_required

files_bp = Blueprint("files", __name__)
STATEMENTS_DIR = "/srv/bank/statements"
UPLOAD_DIR = "/srv/bank/uploads"


@files_bp.route("/statements/download")
@login_required
def download_statement():
    name = request.args.get("file")
    return send_file(os.path.join(STATEMENTS_DIR, name))


@files_bp.route("/uploads/view")
@login_required
def view_upload():
    name = secure_filename(request.args.get("file", ""))
    if not name:
        abort(400)
    return send_file(os.path.join(UPLOAD_DIR, name))


@files_bp.route("/templates/import", methods=["POST"])
@login_required
def import_template():
    template = yaml.load(request.data, Loader=yaml.Loader)
    return {"fields": len(template)}


def read_local_settings(path):
    with open(path) as handle:
        return yaml.safe_load(handle)
