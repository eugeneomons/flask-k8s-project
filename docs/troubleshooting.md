Troubleshooting Guide
This guide covers common issues encountered when deploying the Flask + Postgres + Ingress + TLS stack on Kubernetes.

🔥 1. Ingress Not Routing Traffic
Symptoms
flask.local returns 404

Browser shows “default backend”

Curl returns NGINX 404

Fixes
Ensure Ingress Controller is installed:

Code
kubectl get pods -n ingress-nginx
Confirm Ingress host matches your hosts file:

Code
127.0.0.1 flask.local
Check Ingress rules:

Code
kubectl describe ingress flask-ingress -n python-app


🔐 2. HTTPS Not Working / TLS Secret Empty
Symptoms
Secret exists but has no tls.crt or tls.key

Browser shows insecure connection

cert-manager logs show certificate issued but not written

Fixes
Delete Certificate, CertificateRequests, and Secret:

Code
kubectl delete certificate flask-cert -n python-app
kubectl delete certificaterequest --all -n python-app
kubectl delete secret flask-tls -n python-app
Reapply certificate:

Code
kubectl apply -f k8s/certificate.yaml


🐘 3. Postgres Pod CrashLoopBackOff
Symptoms
StatefulSet pod keeps restarting

Logs show authentication or permission errors

Fixes
Ensure Secret exists:

Code
kubectl get secret postgres-secret -n python-app
Ensure PVC is bound:

Code
kubectl get pvc -n python-app
Check logs:

Code
kubectl logs statefulset/postgres -n python-app


🧬 4. Flask Cannot Connect to Postgres
Symptoms
Flask logs show connection refused

SQLAlchemy errors

500 errors on API

Fixes
Ensure Postgres service name matches env var:

Code
POSTGRES_HOST=postgres
Test DNS inside pod:

Code
kubectl exec -it <flask-pod> -- ping postgres
Test port:

Code
kubectl exec -it <flask-pod> -- nc -zv postgres 5432


🐳 5. Image Pull Errors
Symptoms
Pod stuck in ImagePullBackOff

Kubernetes cannot pull from Docker Hub

Fixes
Ensure image exists:

Code
docker pull eugeneomons/python-app:latest
Ensure Deployment uses correct tag

If private repo, create imagePullSecret

📦 6. PVC Not Binding
Symptoms
PVC stuck in Pending

Postgres pod cannot start

Fixes
Ensure Docker Desktop storage class exists:

Code
kubectl get storageclass
Use:

Code
storageClassName: hostpath
or

Code
storageClassName: local-path
