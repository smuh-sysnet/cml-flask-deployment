FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir --progress-bar off -r requirements.txt
EXPOSE 5556
CMD ["python", "flask_app_login.py"]
