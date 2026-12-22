FROM python:3.9-alpine

RUN apk add --no-cache socat

RUN adduser -D -u 1000 ctf

WORKDIR /home/ctf
COPY server.py .
RUN chmod +x server.py && chown root:root server.py

USER ctf
EXPOSE 1337

CMD ["socat", "TCP-LISTEN:1337,reuseaddr,fork", "EXEC:python3 -u server.py"]
