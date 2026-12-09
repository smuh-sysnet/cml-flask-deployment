#!/bin/bash
set -e

echo "1. Nodige folders aanmaken..."
mkdir -p ~/docker_deployments

echo "2. Controleren of Docker en Git geïnstalleerd zijn..."
if ! command -v docker &> /dev/null; then
    sudo apt update
    sudo apt install -y docker.io git
fi

echo "3. Docker-service activeren en starten..."
sudo systemctl enable docker
sudo systemctl start docker

echo "4. Werking van Docker testen..."
sudo docker info > /dev/null
sudo docker run --rm hello-world
echo "Prep-script succesvol afgerond!"
