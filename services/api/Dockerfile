# Build stage: install dependencies into a virtual environment.
FROM python:3.12-slim AS build
WORKDIR /build
RUN python -m venv /venv
COPY pyproject.toml .
RUN /venv/bin/pip install --no-cache-dir .

# Runtime stage: only the virtual environment and the application code.
FROM python:3.12-slim
WORKDIR /srv
COPY --from=build /venv /venv
ENV PATH="/venv/bin:$PATH" PYTHONUNBUFFERED=1
COPY . .
RUN useradd --no-create-home appuser
USER appuser
EXPOSE 8000
CMD ["./start.sh"]
