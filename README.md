# Automated Deployment of Flask Applications (Deel 1 - venv)

## Applicaties
- **flask_app** (`flask_app/flask_app.py`): Basis Flask webapplicatie op HTTP poort **5555**.
- **flask_app_login** (`flask_app_login/flask_app_login.py`): Login/Signup applicatie met SQLite op HTTPS poort **5556**.

## Installatie
1. Clone deze repository op de CML Linux-server naar `/home/cisco/flask_deployment`.
2. Voer `./prep.sh` uit om de mappen, Python `venv` en dependencies klaar te zetten.
3. Start beide applicaties vanuit de `venv`.

## Deel 2 - Deployment met Docker
### Images bouwen
- `docker build -t flask-app-image ./flask_app`
- `docker build -t flask-app-login-image ./flask_app_login`

### Containers starten
- `docker run -d --name flask-app -p 5555:5555 flask-app-image`
- `docker run -d --name flask-app-login -p 5556:5556 flask-app-login-image`
