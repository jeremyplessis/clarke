# Image de Clarke (recette et prod). En dev, Clarke tourne directement sur le
# Mac de Cécile via Clarke.command, sans Docker.
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH" \
    CLARKE_HOTE=0.0.0.0 \
    CLARKE_PORT=8000 \
    CLARKE_DONNEES=/donnees

RUN apt-get update \
    && apt-get install -y --no-install-recommends rclone sqlite3 \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir "uv>=0.9,<1"

WORKDIR /clarke
COPY pyproject.toml uv.lock README.md ./
RUN uv sync --frozen --no-dev --no-install-project
COPY app ./app
COPY db ./db
COPY outils ./outils
RUN uv sync --frozen --no-dev

ARG CLARKE_VERSION=dev
ENV CLARKE_VERSION=${CLARKE_VERSION}

RUN useradd --create-home --uid 1000 clarke && mkdir -p /donnees && chown clarke /donnees
USER clarke
VOLUME ["/donnees"]
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
    CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8000/health').status == 200 else 1)"
CMD ["python", "-m", "app.main"]
