# Kubernetes notes

Replace image placeholders with the image names you pushed to your registry:
- douaasb/three-tier-backend:latest
- douaasb/three-tier-frontend:latest

For Postgres initialization in Kubernetes, consider building a small custom image that contains init.sql in /docker-entrypoint-initdb.d/ or run a Job that seeds the DB.
