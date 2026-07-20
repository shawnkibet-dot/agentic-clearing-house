FROM python:3.11-slim
RUN pip install --no-cache-dir cryptography fastapi uvicorn
WORKDIR /app
COPY seller.py /app/
EXPOSE 8081
CMD ["python", "seller.py"]
