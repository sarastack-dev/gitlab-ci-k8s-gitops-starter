FROM python:3.12-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim AS runtime
WORKDIR /app

COPY --from=builder /install /usr/local
COPY main.py .

# Compatible with both Kubernetes runAsNonRoot and OpenShift arbitrary UIDs (GID 0)
RUN useradd --uid 10001 --gid 0 --no-create-home --shell /sbin/nologin appuser \
    && chgrp -R 0 /app \
    && chmod -R g=u /app

USER 10001
EXPOSE 8080

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
