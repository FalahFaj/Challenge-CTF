#!/bin/bash
set -e

service postgresql start

su - postgres -c "psql -tc \"SELECT 1 FROM pg_database WHERE datname = 'secretbox'\" | grep -q 1 || psql -c \"CREATE DATABASE secretbox;\""
su - postgres -c "psql -c \"ALTER USER postgres WITH PASSWORD 'password';\""
su - postgres -c "psql -d secretbox -tc \"SELECT 1 FROM information_schema.tables WHERE table_name = 'users'\" | grep -q 1 || psql -d secretbox -f /docker-entrypoint-initdb.d/initdb.sql"

export PORT="${PORT:-1337}"
export USERPASSWORD="${USERPASSWORD:-password}"
export FLAG="${FLAG:-LA26{Rahasia_mah_rahasia_aja_mas_tapi_kok_ditulis_di_sini}}"
export DB_HOST="${DB_HOST:-127.0.0.1}"
export DB_USER="${DB_USER:-postgres}"
export DB_PASSWORD="${DB_PASSWORD:-password}"
export DB_NAME="${DB_NAME:-secretbox}"
export DB_PORT="${DB_PORT:-5432}"

exec node /challenge/src/server.js
