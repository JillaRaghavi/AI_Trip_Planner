from flask import Blueprint, redirect, url_for, session
from auth_service import oauth

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login")
def login():
    redirect_uri = url_for("auth.callback", _external=True)
    return oauth.google.authorize_redirect(redirect_uri)

@auth_bp.route("/callback")
def callback():
    token = oauth.google.authorize_access_token()

    # ✅ CORRECT WAY (NO nonce issue)
    user_info = oauth.google.userinfo()

    session["user"] = {
        "name": user_info["name"],
        "email": user_info["email"],
        "picture": user_info["picture"]
    }

    return redirect("/my-trips")

@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect("/")