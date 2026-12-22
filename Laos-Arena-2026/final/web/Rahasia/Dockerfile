FROM node:20-bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    postgresql \
    postgresql-contrib \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /challenge

RUN npm install --no-package-lock \
    express \
    ejs \
    dotenv \
    pg \
    knex

COPY app/src/ ./src/
COPY db/initdb.sql /docker-entrypoint-initdb.d/initdb.sql
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENV PORT=1337
ENV USERPASSWORD=password
ENV FLAG="LA26{Rahasia_mah_rahasia_aja_mas_tapi_kok_ditulis_di_sini}"
ENV DB_HOST=127.0.0.1
ENV DB_USER=postgres
ENV DB_PASSWORD=password
ENV DB_NAME=secretbox
ENV DB_PORT=5432

EXPOSE 1337

CMD ["/entrypoint.sh"]
