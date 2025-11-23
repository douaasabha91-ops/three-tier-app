# frontend/Dockerfile
FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
COPY nginx.conf /etc/nginx/conf.d/default.conf

# nginx configuration proxy: we will rely on one of two approaches:
# 1) In docker-compose we use nginx and an additional nginx.conf to proxy /api -> backend:5000
# 2) Or we rely on docker-compose networks and use CORS if fetching cross-origin.
# For simplicity, we'll proxy via docker-compose using an nginx.conf if needed.



