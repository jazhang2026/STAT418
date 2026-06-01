FROM python:3.11-slim

WORKDIR /frontend

RUN apt-get update && apt-get install -y \
    libgeos-dev \
    libproj-dev \
    proj-data \
    proj-bin \
    libgdal-dev \
    && rm -rf /var/lib/apt/lists/*

RUN pip install streamlit matplotlib cartopy numpy requests

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "streamlit_app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]