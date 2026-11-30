FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
COPY registries ./registries
COPY migrations ./migrations

RUN pip install --no-cache-dir .

EXPOSE 8080
CMD ["research-orchestrator", "serve", "--host", "0.0.0.0", "--port", "8080"]
