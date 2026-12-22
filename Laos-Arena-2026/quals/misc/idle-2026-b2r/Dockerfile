FROM composer:2.7.7 AS composer_bin

FROM ubuntu:20.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    apache2 \
    libapache2-mod-php7.4 \
    php7.4 \
    php7.4-cli \
    php7.4-mysql \
    php7.4-mbstring \
    php7.4-xml \
    php7.4-zip \
    php7.4-curl \
    php7.4-gd \
    php7.4-bcmath \
    mariadb-server \
    curl \
    git \
    unzip \
    sudo \
    python3 \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

COPY --from=composer_bin /usr/bin/composer /usr/local/bin/composer

RUN a2enmod rewrite \
    && sed -i 's|/var/www/html|/var/www/html/public|g' /etc/apache2/sites-available/000-default.conf \
    && sed -i 's|/var/www/html|/var/www/html/public|g' /etc/apache2/apache2.conf \
    && sed -i 's|AllowOverride None|AllowOverride All|g' /etc/apache2/apache2.conf \
    && sed -i 's|AllowOverride None|AllowOverride All|g' /etc/apache2/sites-available/000-default.conf

RUN useradd -m -s /bin/bash idle \
    && echo 'idle:SunnyDay2026!' | chpasswd

RUN echo 'idle ALL=(ALL) NOPASSWD: /usr/bin/find' > /etc/sudoers.d/idle \
    && chmod 440 /etc/sudoers.d/idle

RUN echo 'password: SunnyDay2026!' > /home/idle/notes.txt \
    && chown idle:idle /home/idle/notes.txt \
    && chmod 644 /home/idle/notes.txt

RUN echo 'LA26{r00t_4cc3ss_gr4nt3d}' > /root/flag.txt \
    && chown root:root /root/flag.txt \
    && chmod 600 /root/flag.txt

WORKDIR /var/www/html

COPY src/ /var/www/html

RUN cp /var/www/html/.env.example /var/www/html/.env \
    && sed -i 's|DB_HOST=.*|DB_HOST=127.0.0.1|' /var/www/html/.env \
    && sed -i 's|DB_DATABASE=.*|DB_DATABASE=idle_unej|' /var/www/html/.env \
    && sed -i 's|DB_USERNAME=.*|DB_USERNAME=idle_user|' /var/www/html/.env \
    && sed -i 's|DB_PASSWORD=.*|DB_PASSWORD=idle_pass_2026|' /var/www/html/.env

RUN composer install --optimize-autoloader --ignore-platform-reqs --no-scripts

RUN rm -f /var/www/html/bootstrap/cache/*.php

RUN chown -R www-data:www-data /var/www/html \
    && chmod -R 755 /var/www/html/storage \
    && chmod -R 755 /var/www/html/bootstrap/cache

COPY entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh

EXPOSE 80

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
