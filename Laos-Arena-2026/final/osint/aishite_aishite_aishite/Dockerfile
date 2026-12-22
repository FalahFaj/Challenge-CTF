FROM ubuntu:24.04
RUN apt-get update && apt-get install -y python3 socat && rm -rf /var/lib/apt/lists/*
RUN useradd -m ctf
WORKDIR /home/ctf
COPY server.py .
RUN chown -R root:root /home/ctf && chmod -R 555 /home/ctf
USER ctf
EXPOSE 1337
CMD ["socat", "TCP-LISTEN:1337,reuseaddr,fork", "EXEC:'python3 -u server.py',pty,stderr,echo=0"]
