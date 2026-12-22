#!/bin/bash
set -e

mkdir -p /var/run/mysqld
chown -R mysql:mysql /var/run/mysqld /var/lib/mysql

mysqld_safe --datadir=/var/lib/mysql &
until mysqladmin ping --silent; do
    sleep 1
done

mysql -e "CREATE DATABASE IF NOT EXISTS idle_unej;"

if ! mysql -e "SELECT 1 FROM idle_unej.users LIMIT 1" 2>/dev/null; then
    mysql idle_unej < /var/www/html/idle_unej.sql

    HASH=$(php -r "echo password_hash('admin123', PASSWORD_BCRYPT);")
    mysql idle_unej -e "UPDATE users SET password='$HASH' WHERE email='himasif@ilkom.com';"
fi

mysql -e "CREATE USER IF NOT EXISTS 'idle_user'@'localhost' IDENTIFIED BY 'idle_pass_2026';"
mysql -e "CREATE USER IF NOT EXISTS 'idle_user'@'127.0.0.1' IDENTIFIED BY 'idle_pass_2026';"
mysql -e "GRANT ALL PRIVILEGES ON idle_unej.* TO 'idle_user'@'localhost';"
mysql -e "GRANT ALL PRIVILEGES ON idle_unej.* TO 'idle_user'@'127.0.0.1';"
mysql -e "FLUSH PRIVILEGES;"

exec apachectl -D FOREGROUND
