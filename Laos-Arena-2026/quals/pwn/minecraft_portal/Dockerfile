# syntax=docker/dockerfile:1
# =============================================================================
#  LAOS ARENA 2026 - pwn : Minecraft Portal Dimension
#  Base ubuntu:24.04 -> glibc 2.39 (samain sama tempat solver diuji)
# =============================================================================
FROM ubuntu:24.04 AS build
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev \
 && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY src/ /build/
RUN bash build.sh

FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
# socat -> jalanin binary sebagai service TCP
RUN apt-get update && apt-get install -y --no-install-recommends socat \
 && rm -rf /var/lib/apt/lists/* \
 && useradd -m -u 1337 ctf
WORKDIR /home/ctf
COPY --from=build /build/minecraft_portal ./
COPY entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh
# flag default (bisa di-override lewat env FLAG / platform dynamic flag)
ENV FLAG="LA26{you_entered_nether_dimension!!_what_about_next_dimension?}"
EXPOSE 1337
ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
