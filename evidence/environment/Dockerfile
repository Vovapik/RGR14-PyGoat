FROM python:3.12-slim-bookworm
COPY runtime.txt /tmp/runtime.txt
RUN pip install --no-cache-dir -r /tmp/runtime.txt && pip check
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/app:/tests
WORKDIR /app
USER 65534:65534
