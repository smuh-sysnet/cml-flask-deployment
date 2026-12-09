# Automated Deployment of Flask Applications (Deel 1 - venv)

## Applicaties
- **flask_app** (`flask_app/flask_app.py`): Basis Flask webapplicatie op HTTP poort **5555**.
- **flask_app_login** (`flask_app_login/flask_app_login.py`): Login/Signup applicatie met SQLite op HTTPS poort **5556**.

## Installatie
1. Clone deze repository op de CML Linux-server naar `/home/cisco/flask_deployment`.
2. Voer `./prep.sh` uit om de mappen, Python `venv` en dependencies klaar te zetten.
3. Start beide applicaties vanuit de `venv`.
