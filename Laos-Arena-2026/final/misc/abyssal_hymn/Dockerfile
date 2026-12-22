FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends socat \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m ctf
WORKDIR /app

COPY remote/server.py /app/server.py
COPY remote/flag.txt /app/flag.txt
RUN chmod 555 /app/server.py && chmod 444 /app/flag.txt

USER ctf
EXPOSE 1337

CMD ["socat", "TCP-LISTEN:1337,reuseaddr,fork", "EXEC:python3 -u /app/server.py,stderr"]
