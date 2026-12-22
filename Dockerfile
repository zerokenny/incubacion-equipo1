# API · se construye igual para el Codespace y para AWS
FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ ./app
COPY tests/ ./tests
# La versión queda grabada en la imagen: docker build --build-arg VERSION=v1 ...
ARG VERSION=dev
ENV APP_VERSION=$VERSION
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
