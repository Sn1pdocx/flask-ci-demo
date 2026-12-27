from flask import Flask


def create_app(config=None):
    # Створення вебзастосунку
    app = Flask(__name__)

    # Застосування додаткових налаштувань
    if config:
        app.config.update(config)

    # Підключення маршрутів
    from .routes import bp
    app.register_blueprint(bp)

    return app