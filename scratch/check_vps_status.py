# -*- coding: utf-8 -*-
import paramiko

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect("216.245.140.42", port=22, username="root", password="DbIE50EglKtx8QhDwpg4", timeout=10)
stdin, stdout, stderr = ssh.exec_command("ps aux | grep -iE 'apt|sdk|gradle|java|wget|unzip' | grep -v grep")
print("Active processes on VPS:")
print(stdout.read().decode())

stdin, stdout, stderr = ssh.exec_command("ls -la /opt/panchang/static/panchang.apk /opt/panchang-android/app/build/outputs/apk/debug/app-debug.apk 2>/dev/null || true")
print("APK file status:")
print(stdout.read().decode())

ssh.close()
