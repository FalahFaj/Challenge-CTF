FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends python3 socat \
    && rm -rf /var/lib/apt/lists/* \
    && useradd -m ctf

WORKDIR /home/ctf
COPY src/server.py /home/ctf/server.py
RUN chown -R root:root /home/ctf && chmod -R 555 /home/ctf

ENV FLAG="LA26{abrakatabra_pandora_box_and_cassandra_quadratic_curve_via_ieee754_53bit_mantissa_and_david_gay_dtoa_paper}"

USER ctf
EXPOSE 1337

CMD ["socat", "TCP-LISTEN:1337,reuseaddr,fork", "EXEC:python3 -u /home/ctf/server.py,stderr"]
