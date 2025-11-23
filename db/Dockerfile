# db/Dockerfile
FROM postgres:15-alpine

# Environment variables can be supplied in docker-compose or at runtime.
# Copy initialization script(s) to /docker-entrypoint-initdb.d/
COPY init.sql /docker-entrypoint-initdb.d/
