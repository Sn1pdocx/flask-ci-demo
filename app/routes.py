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

@bp.get("/api/stats")
def stats():
    values = request.args.getlist("v", type=float)

    if not values:
        return jsonify(error="Немає значень"), 400

    mean = sum(values) / len(values)

    if len(values) > 1:
        var = sum((x - mean) ** 2 for x in values) / (len(values) - 1)
    else:
        var = 0.0

    return jsonify(count=len(values), mean=mean,
                   min=min(values), max=max(values), variance=var)