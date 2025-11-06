# syntax=docker/dockerfile:1

# Используем slim-образ Python (можно заменить на 3.12+ при необходимости)
ARG PYTHON_VERSION=3.11
FROM python:${PYTHON_VERSION}-slim-trixie AS base

# The installer requires curl (and certificates) to download the release archive
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates

# Download the latest installer
ADD https://astral.sh/uv/install.sh /uv-installer.sh

# Run the installer then remove it
RUN sh /uv-installer.sh && rm /uv-installer.sh

# Ensure the installed binary is on the `PATH`
ENV PATH="/root/.local/bin/:$PATH"

# Настройки среды
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Добавляем системного пользователя без root-доступа
#ARG UID=10001
#RUN adduser \
#    --disabled-password \
#    --gecos "" \
#    --home "/nonexistent" \
#    --shell "/sbin/nologin" \
#    --no-create-home \
#    --uid "${UID}" \
#    appuser

# Копируем исходники в контейнер
COPY . .

# Устанавливаем зависимости через uv (создает .venv внутри контейнера)
RUN uv sync --locked

# Переключаемся на непривилегированного пользователя
#USER appuser

# Открываем порт приложения
EXPOSE 80

# Запускаем FastAPI-приложение через uv + gunicorn
CMD ["uv", "run", "main.py"]