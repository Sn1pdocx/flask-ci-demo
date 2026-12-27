FROM python:3.13-slim

WORKDIR /app

# Встановлення залежностей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копіювання коду застосунку
COPY app/ ./app/

# Створення непривілейованого користувача
RUN useradd --create-home appuser
USER appuser

# Порт вебзастосунку
EXPOSE 8000

# Запуск застосунку через Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app:create_app()"]