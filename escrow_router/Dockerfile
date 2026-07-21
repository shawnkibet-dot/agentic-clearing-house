FROM python:3.11-slim
RUN pip install --no-cache-dir cryptography fastapi uvicorn
WORKDIR /app
COPY schema_rules.json /app/
COPY deterministic_judge.py /app/
EXPOSE 8080
CMD ["python", "deterministic_judge.py"]
