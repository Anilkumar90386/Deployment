FROM python:3.10-slim

WORKDIR /app

RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

COPY . .

EXPOSE 9002
CMD ["gunicorn", \
     "--workers", "2", \
     "--threads", "2", \
     "--timeout", "120", \
     "--bind", "0.0.0.0:9002", \
     "ChatBotBackend.wsgi:application"]

