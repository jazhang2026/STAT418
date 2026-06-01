FROM python:3.11-slim

WORKDIR /backend

RUN pip install fastapi uvicorn xgboost scikit-learn numpy pandas

COPY main.py .

COPY model/ model/

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]