FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
	PYTHONUNBUFFERED=1 \
	DATABASE_DIR=/app/database \
	DB_FILE=/app/database/tradingplatform.db \
	LOG_FILE=/app/logs/tradingplatform.log \
	PYTHONPATH=/app/src \
	PATH="/app/.venv/bin:$PATH"


WORKDIR /app

COPY src/ ./src/
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /app/requirements.txt

RUN useradd --create-home --shell /usr/sbin/nologin appuser \
	&& mkdir -p /app/database /app/logs \
	&& chown -R appuser:appuser /app

USER appuser
EXPOSE 8000

CMD ["python", "-m", "uvicorn", "api.api:app", "--host", "0.0.0.0", "--port", "8000"]
