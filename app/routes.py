from flask import Blueprint, jsonify, request

bp = Blueprint("main", __name__)


# Головна сторінка
@bp.get("/")
def index():
    return jsonify(message="Hello from Flask CI demo")


# Перевірка працездатності застосунку
@bp.get("/health")
def health():
    return jsonify(status="ok")


# API для ділення двох чисел
@bp.get("/api/divide")
def divide():
    try:
        a = float(request.args["a"])
        b = float(request.args["b"])
    except (KeyError, ValueError):
        return jsonify(error="Параметри a і b мають бути числами"), 400

    # Перевірка ділення на нуль
    if b == 0:
        return jsonify(error="Ділення на нуль"), 400

    return jsonify(result=a / b)