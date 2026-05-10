from flask import Blueprint, jsonify, render_template

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def home():

    message = "API is running!"
    return render_template(
        "index.html",
        message = message
    )

    #return jsonify({
    #    "message": "API running"
    #})

@main_bp.route("/login")
def login():

    message = "API is running!"
    return render_template(
        "login.html",
        message = message
    )