FROM python:3.11-slim

WORKDIR /app
RUN apt-get update && apt-get install -y curl
RUN apt-get update && apt-get install -y iputils-ping

COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt
COPY . .

CMD ["python", "slave.py"]