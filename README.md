Flask + PostgreSQL on Kubernetes (Ingress, TLS, Docker Hub)
A production‑style Kubernetes deployment featuring:

Flask API (Dockerized & deployed via Deployment)

PostgreSQL database (StatefulSet + PVC)

NGINX Ingress Controller

cert‑manager TLS automation

Docker Hub image workflow

Secrets for DB credentials

Namespace isolation (python-app)

🚀 What This Project Demonstrates
Containerizing a Python Flask app

Running Postgres with persistent storage

Connecting Flask ↔ Postgres inside Kubernetes

Publishing images to Docker Hub

Exposing services through NGINX Ingress

Automating TLS with cert‑manager

Organizing manifests into a clean GitOps‑style structure


📂 Project Structure
Code
app/                # Flask application + Dockerfile
k8s/
  flask/            # Deployment + Service
  postgres/         # StatefulSet + PVC + Secret + Service
  ingress.yaml      # NGINX routing
  certificate.yaml  # TLS certificate
  clusterissuer.yaml# cert-manager issuer
docs/
  architecture.md   # System architecture
  troubleshooting.md# Common issues
README.md

🐳 Docker Hub Workflow
Code
docker build -t flask-k8s-app:latest ./app
docker tag flask-k8s-app:latest eugeneomons/flask-k8s-app:latest
docker push eugeneomons/flask-k8s-app:latest
Your Kubernetes Deployment pulls this image automatically.

🛠️ Deploying to Kubernetes
Code
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/postgres/
kubectl apply -f k8s/flask/
kubectl apply -f k8s/clusterissuer.yaml
kubectl apply -f k8s/certificate.yaml
kubectl apply -f k8s/ingress.yaml

🌐 Accessing the App
Add to your hosts file:

Code
127.0.0.1   flask.local
Then open:

Code
http://flask.local
https://flask.local
🧬 Flask ↔ Postgres Configuration
Environment variables (in Deployment):

Code
POSTGRES_HOST=postgres
POSTGRES_DB=flaskdb
POSTGRES_USER=appuser
POSTGRES_PASSWORD=apppass
SQLAlchemy example:

python
app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"postgresql://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}"
    f"@{os.getenv('POSTGRES_HOST')}:5432/{os.getenv('POSTGRES_DB')}"
)
🗄️ Postgres Storage
StatefulSet ensures stable identity

PVC ensures data persists across restarts


🔐 TLS
cert‑manager issues a self‑signed certificate

Ingress terminates HTTPS using flask-tls secret

🧰 Troubleshooting
See docs/troubleshooting.md for common issues with:

TLS

Ingress routing

Docker Hub pulls

StatefulSet storage

📄 License
MIT License
