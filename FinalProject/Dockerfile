FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PORT=3000
ENV DATA_DIR=/app/data
EXPOSE 3000
CMD ["python", "app.py"]
