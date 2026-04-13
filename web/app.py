from flask import Flask, render_template, request, redirect, url_for, flash
from core.config import SECRET_KEY, SITE_URL
from database.db import init_db
from services.code_service import create_registration_code

app = Flask(__name__)
app.secret_key = SECRET_KEY

init_db()


@app.route("/")
def index():
    return render_template("index.html", site_url=SITE_URL)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        role = request.form.get("role", "").strip()
        institution = request.form.get("institution", "").strip()
        group_name = request.form.get("group_name", "").strip()
        subject_name = request.form.get("subject_name", "").strip()
        email = request.form.get("email", "").strip()
        telegram_username = request.form.get("telegram_username", "").strip()

        if not full_name or not role or not institution:
            flash("Заполните обязательные поля: ФИО, роль и учебное заведение.")
            return redirect(url_for("register"))

        code = create_registration_code(
            full_name=full_name,
            role=role,
            institution=institution,
            group_name=group_name,
            subject_name=subject_name,
            email=email,
            telegram_username=telegram_username,
        )

        return render_template("success.html", code=code)

    return render_template("register.html")