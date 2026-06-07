from flask import Blueprint, request
from config.supabase import supabase

auth_bp = Blueprint("auth", __name__)

def get_current_user():
    token = request.headers.get("Authorization")

    if not token:
        return None

    token = token.replace("Bearer ", "")

    try:
        user = supabase.auth.get_user(token)
        return user.user
    except:
        return None

@auth_bp.route("/test")
def test_auth():
    return {
        "message": "Auth Route Working"
    }

@auth_bp.route("/profile", methods=["GET"])
def profile():

    user = get_current_user()

    if not user:
        return {
            "success": False,
            "message": "Unauthorized"
        }, 401

    return {
        "success": True,
        "id": user.id,
        "email": user.email
    }


@auth_bp.route("/google")
def google_login():
    try:
        result = supabase.auth.sign_in_with_oauth({
            "provider": "google",
            "options": {
                "redirect_to": "http://localhost:3000"
            }
        })

        return {
            "success": True,
            "url": result.url
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }, 500
    
@auth_bp.route("/register", methods=["POST"])
def register():
    try:
        data = request.json

        email = data.get("email")
        password = data.get("password")

        result = supabase.auth.sign_up({
            "email": email,
            "password": password
        })

        return {
            "success": True,
            "message": "User Registered Successfully",
            "email": email
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }, 500

@auth_bp.route("/login", methods=["POST"])
def login():
    try:
        data = request.json

        email = data.get("email")
        password = data.get("password")

        result = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })

        return {
            "success": True,
            "message": "Login Successful",
            "user_id": result.user.id,
            "email": result.user.email,
            "access_token": result.session.access_token
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }, 500