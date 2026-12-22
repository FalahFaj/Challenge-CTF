FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends socat \
 && rm -rf /var/lib/apt/lists/* \
 && useradd -m -u 1337 ctf

WORKDIR /home/ctf
COPY dist/rektorat_unej /home/ctf/rektorat_unej
COPY entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /home/ctf/rektorat_unej /usr/local/bin/entrypoint.sh

ENV FLAG="LA26{r3kt0r4t_pwn3d_0RW_m4st3r_gg}"
EXPOSE 1337
ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
