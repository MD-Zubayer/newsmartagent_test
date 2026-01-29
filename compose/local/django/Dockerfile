# ===== Base Python Image =====
FROM ghcr.io/astral-sh/uv:python3.13-bookworm-slim AS python

# ===== Python Build Stage =====
FROM python AS python-build-stage

# App working directory
ARG APP_HOME=/app
WORKDIR ${APP_HOME}

# ===== Python & UV env vars =====
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=0 \
    PATH="/${APP_HOME}/.venv/bin:$PATH" \
    PYTHONPATH="${APP_HOME}/.venv/lib/python3.13/site-packages:${PYTHONPATH:-}"

# ===== Install system dependencies =====
RUN apt-get update && apt-get install --no-install-recommends -y \
    build-essential \
    libpq-dev \
    gettext \
    wait-for-it \
    sudo \
    git \
    bash-completion \
    nano \
    ssh \
 && rm -rf /var/lib/apt/lists/*

# ===== Install Python dependencies with caching =====
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    --mount=type=bind,source=uv.lock,target=uv.lock:rw \
    uv sync --no-install-project

# Copy all app files
COPY . ${APP_HOME}

RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    --mount=type=bind,source=uv.lock,target=uv.lock:rw \
    uv sync

# ===== Create devcontainer user =====
RUN groupadd --gid 1000 dev-user \
 && useradd --uid 1000 --gid dev-user --shell /bin/bash --create-home dev-user \
 && echo "dev-user ALL=(root) NOPASSWD:ALL" > /etc/sudoers.d/dev-user \
 && chmod 0440 /etc/sudoers.d/dev-user

# ===== Entrypoints & Scripts =====
COPY ./compose/production/django/entrypoint /entrypoint
RUN sed -i 's/\r$//g' /entrypoint && chmod +x /entrypoint

COPY ./compose/local/django/start /start
RUN sed -i 's/\r$//g' /start && chmod +x /start

COPY ./compose/local/django/celery/worker/start /start-celeryworker
RUN sed -i 's/\r$//g' /start-celeryworker && chmod +x /start-celeryworker

COPY ./compose/local/django/celery/beat/start /start-celerybeat
RUN sed -i 's/\r$//g' /start-celerybeat && chmod +x /start-celerybeat

COPY ./compose/local/django/celery/flower/start /start-flower
RUN sed -i 's/\r$//g' /start-flower && chmod +x /start-flower

# ===== Final Entrypoint =====
ENTRYPOINT ["/entrypoint"]
