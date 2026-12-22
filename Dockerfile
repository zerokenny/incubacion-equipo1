# API · se construye igual para el Codespace y para AWS
FROM python:3.12-slim
# Adaptador: en Docker no hace nada; en AWS Lambda traduce las peticiones a HTTP
COPY --from=public.ecr.aws/awsguru/aws-lambda-adapter:1.1.0 /lambda-adapter /opt/extensions/lambda-adapter
ENV AWS_LWA_PORT=8000 AWS_LWA_READINESS_CHECK_PATH=/version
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
