# -*- coding: utf-8 -*-
import os
import tarfile
import io
import paramiko
import time
import urllib.request
import json

VPS_HOST = "216.245.140.42"
VPS_PORT = 22
VPS_USER = "root"
VPS_PASS = "DbIE50EglKtx8QhDwpg4"
REMOTE_DIR = "/opt/panchang"

FILES_TO_UPDATE = [
    "app.py",
    "drik_core_engine.py",
    "templates/index.html"
]

print("=== 1. PREPARING FILES TO UPDATE ===")
tar_buffer = io.BytesIO()
with tarfile.open(fileobj=tar_buffer, mode="w:gz") as tar:
    for rel_path in FILES_TO_UPDATE:
        if os.path.exists(rel_path):
            tar.add(rel_path, arcname=rel_path)
            print(f"   + Added {rel_path} ({os.path.getsize(rel_path)} bytes)")
tar_buffer.seek(0)
tar_bytes = tar_buffer.getvalue()

print("\n=== 2. CONNECTING TO VPS VIA SSH ===")
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect(VPS_HOST, port=VPS_PORT, username=VPS_USER, password=VPS_PASS, timeout=15)
print("Connected to VPS!")

def run_cmd(cmd, desc=""):
    print(f"\n>> [{desc}] Running: {cmd}")
    stdin, stdout, stderr = ssh.exec_command(cmd)
    exit_status = stdout.channel.recv_exit_status()
    out = stdout.read().decode().strip()
    err = stderr.read().decode().strip()
    if out:
        print("   STDOUT:", out[:500] + ("..." if len(out) > 500 else ""))
    if err and exit_status != 0:
        print("   STDERR:", err[:500] + ("..." if len(err) > 500 else ""))
    if exit_status != 0:
        print(f"   [WARN] Exit code: {exit_status}")
    return exit_status, out

# SFTP Upload
print("\n=== 3. UPLOADING UPDATES VIA SFTP ===")
sftp = ssh.open_sftp()
with sftp.file(f"{REMOTE_DIR}/update_bundle.tar.gz", "wb") as remote_file:
    remote_file.write(tar_bytes)
print("Uploaded update_bundle.tar.gz!")

# Extract on VPS
run_cmd(f"cd {REMOTE_DIR} && tar -xzvf update_bundle.tar.gz && rm update_bundle.tar.gz", "Extract update bundle")

# Restart Panchang Service
print("\n=== 4. RESTARTING PANCHANG SERVICE ===")
run_cmd("systemctl restart panchang", "Restart panchang.service")
time.sleep(2)
status_code, status_out = run_cmd("systemctl is-active panchang", "Check service status")
print(f"Panchang service active: {status_out}")

# Verify Web Endpoints on VPS
print("\n=== 5. VERIFYING LIVE WEB ENDPOINTS ON VPS ===")
try:
    res = urllib.request.urlopen(f"http://{VPS_HOST}:5000/", timeout=10)
    print(f"GET / -> Status: {res.status}, Length: {len(res.read())}")
    
    # Test Calendar .ICS
    res_ics = urllib.request.urlopen(f"http://{VPS_HOST}:5000/api/calendar.ics?year=2026", timeout=10)
    ics_bytes = res_ics.read()
    print(f"GET /api/calendar.ics -> Status: {res_ics.status}, Size: {len(ics_bytes)} bytes")
    
    # Test Geocode
    res_geo = json.loads(urllib.request.urlopen(f"http://{VPS_HOST}:5000/api/geocode?q=Vrindavan", timeout=10).read().decode())
    print(f"GET /api/geocode?q=Vrindavan -> Found: {res_geo.get('count')} results: {res_geo.get('results', [{}])[0].get('name')}")
    
    # Test Panchang Gochar Akshar
    req_panchang = urllib.request.Request(
        f"http://{VPS_HOST}:5000/api/panchang",
        data=json.dumps({"lat": 28.6139, "lon": 77.209, "date": "2026-03-20"}).encode(),
        headers={"Content-Type": "application/json"}
    )
    res_panchang = json.loads(urllib.request.urlopen(req_panchang, timeout=10).read().decode())
    rashifal = res_panchang.get("data", {}).get("drik_extensions", {}).get("daily_gochar_phal", [])
    print(f"POST /api/panchang -> Rashifal Count: {len(rashifal)}")
    if rashifal:
        print(f"Sample Rashi: {rashifal[0].get('rashi_hi')} | Akshar: {rashifal[0].get('akshar')}")
except Exception as e:
    print(f"[ERROR] Failed verifying web endpoints: {e}")

# Build Native Android APK
print("\n=== 6. COMPILING NATIVE ANDROID APK ON VPS ===")
# Ensure gradlew executable or run gradle directly
gradle_cmd = "cd /opt/panchang-android && /opt/panchang-android/gradle-8.2/bin/gradle assembleDebug --no-daemon"
exit_code, gradle_out = run_cmd(gradle_cmd, "Assemble Debug APK")

if exit_code == 0:
    print("\nAPK compilation succeeded! Copying to static download directory...")
    run_cmd("mkdir -p /opt/panchang/static && cp /opt/panchang-android/app/build/outputs/apk/debug/app-debug.apk /opt/panchang/static/panchang.apk && chmod 644 /opt/panchang/static/panchang.apk", "Copy APK to static")
    
    # Download the APK to local machine
    print("\nDownloading updated APK to local workspace (g:\\panchange\\panchang.apk)...")
    sftp.get("/opt/panchang/static/panchang.apk", "g:\\panchange\\panchang.apk")
    local_apk_size = os.path.getsize("g:\\panchange\\panchang.apk")
    print(f"Local APK updated successfully! Size: {local_apk_size} bytes ({local_apk_size/(1024*1024):.2f} MB)")
else:
    print("\n[ERROR] APK Compilation failed!")

sftp.close()
ssh.close()
print("\n=== ALL DEPLOYMENT & APK STEPS COMPLETED! ===")
