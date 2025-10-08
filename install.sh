#!/bin/bash
# Install dependencies
sudo apt update
sudo apt install -y python3-pip nginx docker.io
pip3 install --user -r requirements.txt

# Create systemd service
sudo tee /etc/systemd/system/devopsfetch.service > /dev/null <<EOF
[Unit]
Description=DevOps Fetch Monitoring Service
After=network.target

[Service]
Type=simple
ExecStart=$(pwd)/devopsfetch.py -p
Restart=always
User=$USER

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable devopsfetch
sudo systemctl start devopsfetch

echo "Installation complete. Service started."
