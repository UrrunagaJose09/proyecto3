FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install flet requests

EXPOSE 8550

CMD ["python", "app.py"]
