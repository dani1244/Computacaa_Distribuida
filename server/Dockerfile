FROM python:3.11-slim

WORKDIR /

COPY requirements.txt requirements.txt

RUN pip3 install -r requirements.txt

COPY *.py . 
COPY success.jpg success.jpg

CMD [ "python3", "run.py"]
