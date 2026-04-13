from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, current_user
from app import db
from app.models import User, UserInfo

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.feed"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()

        if not all([username, email, password, first_name, last_name]):
            flash("All fields are required.", "danger")
            return redirect(url_for("auth.register"))

        if User.query.filter_by(username=username).first():
            flash("Username already exists.", "danger")
            return redirect(url_for("auth.register"))

        if User.query.filter_by(email=email).first():
            flash("Email already exists.", "danger")
            return redirect(url_for("auth.register"))

        user = User(username=username, email=email)
        user.set_password(password)

        db.session.add(user)
        db.session.flush()

        info = UserInfo(
            user_id=user.user_id,
            first_name=first_name,
            last_name=last_name,
            bio="I create for the hive.",
            address=""
        )

        db.session.add(info)
        db.session.commit()

        flash("Registration complete. Enter the hive.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.feed"))

    if request.method == "POST":
        login_value = request.form.get("login", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter(
            (User.username == login_value) | (User.email == login_value.lower())
        ).first()

        if user and user.check_password(password):
            if user.is_banned:
                flash("Your account has been banned from the hive.", "danger")
                return redirect(url_for("auth.login"))
                
            login_user(user)
            flash("Welcome back to Art-Hive.", "success")
            return redirect(url_for("main.feed"))

        flash("Invalid credentials.", "danger")
        return redirect(url_for("auth.login"))

    return render_template("auth/login.html")

@auth_bp.route("/logout")
def logout():
    logout_user()
    flash("You logged out.", "warning")
    return redirect(url_for("auth.login"))
