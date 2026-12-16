from flask import Flask

import config
from auth import auth_bp
from accounts import accounts_bp
from admin import admin_bp
from files import files_bp

app = Flask(__name__)
app.config["SECRET_KEY"] = config.JWT_SECRET

app.register_blueprint(auth_bp)
app.register_blueprint(accounts_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(files_bp)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    # todo: отключить debug перед выкладкой
    app.run(host="0.0.0.0", port=5000, debug=True)
