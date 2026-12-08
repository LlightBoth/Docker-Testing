FROM python:alpine3.25

WORKDIR /app 

RUN pip install -r requirements.txt

COPY . .

EXPOSE 3000

CMD ["python", "main.js"]