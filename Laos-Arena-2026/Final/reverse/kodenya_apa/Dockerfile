FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends socat \
    && rm -rf /var/lib/apt/lists/* \
    && /usr/sbin/userdel -r ubuntu \
    && /usr/sbin/useradd --no-create-home -u 1000 user

COPY remote/flag.txt /flag.txt
COPY dist/chall /home/user/challenge
RUN chmod 644 /flag.txt && chmod +x /home/user/challenge

USER user
WORKDIR /home/user
EXPOSE 1337

CMD ["socat", "TCP-LISTEN:1337,reuseaddr,fork", "EXEC:/home/user/challenge,stderr"]
