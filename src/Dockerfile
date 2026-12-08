FROM node:22.23.5-alpine3.24

WORKDIR /app 

COPY package*.json .

RUN npm install

COPY . .

EXPOSE 3000

CMD ["nodemon", "main.js"]