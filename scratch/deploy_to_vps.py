# -*- coding: utf-8 -*-
import os
import tarfile
import io
import paramiko
import time

VPS_HOST = "216.245.140.42"
VPS_PORT = 22
VPS_USER = "root"
VPS_PASS = "DbIE50EglKtx8QhDwpg4"
REMOTE_DIR = "/opt/panchang"

FILES_TO_DEPLOY = [
    "app.py",
    "drik_core_engine.py",
    "vedic_advanced.py",
    "pure_rules_master.py",
    "muhurat_finder.py",
    "sadesati_engine.py",
    "kundali_engine.py",
    "dasha_engine.py",
    "ashtakoota.py",
    "disha_engine.py",
    "vedic_time_engine.py",
    "templates/index.html"
]

print("1. Creating in-memory tarball of project files...")
tar_buffer = io.BytesIO()
with tarfile.open(fileobj=tar_buffer, mode="w:gz") as tar:
    for rel_path in FILES_TO_DEPLOY:
        if os.path.exists(rel_path):
            tar.add(rel_path, arcname=rel_path)
            print(f"   + Added {rel_path}")
        else:
            print(f"   ! Missing file: {rel_path}")
tar_buffer.seek(0)
tar_bytes = tar_buffer.getvalue()
print(f"Tarball created. Size: {len(tar_bytes)} bytes ({len(tar_bytes)/1024:.1f} KB)")

print("\n2. Connecting to VPS via SSH...")
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect(VPS_HOST, port=VPS_PORT, username=VPS_USER, password=VPS_PASS, timeout=15)
print("Connected successfully!")

def run_cmd(cmd, desc=""):
    print(f"\n>> [{desc}] Running: {cmd}")
    stdin, stdout, stderr = ssh.exec_command(cmd)
    exit_status = stdout.channel.recv_exit_status()
    out = stdout.read().decode().strip()
    err = stderr.read().decode().strip()
    if out:
        print("   STDOUT:", out)
    if err and exit_status != 0:
        print("   STDERR:", err)
    if exit_status != 0:
        print(f"   [WARN] Exit status: {exit_status}")
    return exit_status, out

# Check apt and python3-venv
run_cmd("mkdir -p /opt/panchang/templates", "Create directories")

# Upload tarball via SFTP
print("\n3. Uploading tarball via SFTP...")
sftp = ssh.open_sftp()
with sftp.file("/opt/panchang/bundle.tar.gz", "wb") as remote_file:
    remote_file.write(tar_bytes)
sftp.close()
print("Uploaded bundle.tar.gz successfully!")

# Extract tarball on VPS
run_cmd("cd /opt/panchang && tar -xzvf bundle.tar.gz && rm bundle.tar.gz", "Extract files")

# Setup Python Virtual Environment
run_cmd("apt-get update -y && apt-get install -y python3-venv python3-pip gcc python3-dev build-essential", "Install venv and build tools")
run_cmd("python3 -m venv /opt/panchang/venv", "Create Virtual Environment")
run_cmd("/opt/panchang/venv/bin/pip install --upgrade pip", "Upgrade pip")
run_cmd("/opt/panchang/venv/bin/pip install flask pyswisseph ephem pytz gunicorn requests", "Install python dependencies")

# Test app import in venv
run_cmd("cd /opt/panchang && /opt/panchang/venv/bin/python -c 'import app; print(\"App imported in venv successfully!\")'", "Verify app in venv")

# Create Systemd Service for Panchang on port 5000
service_content = """[Unit]
Description=Sanatan Drik Panchang Web Application
After=network.target

[Service]
User=root
WorkingDirectory=/opt/panchang
ExecStart=/opt/panchang/venv/bin/gunicorn -w 2 -b 0.0.0.0:5000 --timeout 120 app:app
Restart=always
RestartSec=5
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target
"""

print("\n4. Creating systemd service panchang.service...")
sftp = ssh.open_sftp()
with sftp.file("/etc/systemd/system/panchang.service", "w") as sf:
    sf.write(service_content)
sftp.close()

run_cmd("systemctl daemon-reload && systemctl enable panchang && systemctl restart panchang", "Enable and Start Panchang Service")
time.sleep(3)
run_cmd("systemctl status panchang --no-pager", "Check Service Status")

# Open Port 5000 in ufw
run_cmd("ufw allow 5000/tcp || true", "Allow Port 5000 in Firewall")

# Check listening ports
run_cmd("netstat -tuln || ss -tuln", "Check Listening Ports")

# Test local curl
run_cmd("curl -I http://127.0.0.1:5000/", "Test Local HTTP Response")

ssh.close()
print("\nDeployment script completed!")
