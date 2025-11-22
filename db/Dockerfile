FROM postgres:16-alpine
ENV POSTGRES_USER=appuser \
    POSTGRES_PASSWORD=apppassword \
    POSTGRES_DB=appdb
COPY init.sql /docker-entrypoint-initdb.d/init.sql