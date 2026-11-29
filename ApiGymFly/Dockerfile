FROM python:3.13

WORKDIR /code

COPY dependances.txt .

RUN pip install --no-cache-dir --upgrade -r dependances.txt

COPY app /code/app
COPY tests /code/tests

EXPOSE 8080

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]