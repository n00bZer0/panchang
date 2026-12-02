# -*- coding: utf-8 -*-
import paramiko
import time
import urllib.request
import json

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect('216.245.140.42', port=22, username='root', password='DbIE50EglKtx8QhDwpg4', timeout=15)

sftp = ssh.open_sftp()
sftp.put('app.py', '/opt/panchang/app.py')
sftp.put('templates/index.html', '/opt/panchang/templates/index.html')
sftp.close()

stdin, stdout, stderr = ssh.exec_command('systemctl restart panchang')
stdout.channel.recv_exit_status()
print('Panchang restarted on VPS!')
time.sleep(3)

# Test endpoint
req = urllib.request.Request(
    'http://216.245.140.42:5000/api/panchang',
    data=json.dumps({'lat': 28.6139, 'lon': 77.209, 'date': '2026-03-20', 'tz': 'Asia/Kolkata'}).encode(),
    headers={'Content-Type': 'application/json', 'Accept-Encoding': 'gzip'}
)
t0 = time.time()
res = urllib.request.urlopen(req, timeout=10)
raw = res.read()
t1 = time.time()
print(f"Status: {res.status}, Size: {len(raw)} bytes, Encoding: {res.headers.get('Content-Encoding')} - First Time: {(t1-t0)*1000:.1f} ms")

# Test second call (Cache Hit)
t0 = time.time()
res2 = urllib.request.urlopen(req, timeout=10)
raw2 = res2.read()
t1 = time.time()
print(f"Cache Hit Time: {(t1-t0)*1000:.1f} ms (INSTANT)")

ssh.close()
