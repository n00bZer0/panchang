# -*- coding: utf-8 -*-
import paramiko

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect("216.245.140.42", port=22, username="root", password="DbIE50EglKtx8QhDwpg4", timeout=15)

settings_content = """pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.PREFER_SETTINGS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "PanchangApp"
include ':app'
"""

root_build_gradle = """buildscript {
    repositories {
        google()
        mavenCentral()
    }
    dependencies {
        classpath 'com.android.tools.build:gradle:8.2.2'
    }
}
"""

sftp = ssh.open_sftp()
with sftp.file("/opt/panchang-android/settings.gradle", "w") as f:
    f.write(settings_content)
with sftp.file("/opt/panchang-android/build.gradle", "w") as f:
    f.write(root_build_gradle)
sftp.close()

print("Files updated on VPS. Starting Gradle build...")
cmd = """export ANDROID_HOME=/opt/android-sdk
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
export PATH=$JAVA_HOME/bin:$ANDROID_HOME/cmdline-tools/latest/bin:$PATH
cd /opt/panchang-android
/opt/panchang-android/gradle-8.2/bin/gradle assembleDebug --no-daemon
"""

stdin, stdout, stderr = ssh.exec_command(cmd)
exit_status = stdout.channel.recv_exit_status()
out = stdout.read().decode()
err = stderr.read().decode()

print("Exit status:", exit_status)
if out:
    print("STDOUT:\n", out[-1200:])
if err and exit_status != 0:
    print("STDERR:\n", err[-1200:])

if exit_status == 0:
    print("\nBUILD SUCCESS! Copying APK to web static folder and downloading...")
    ssh.exec_command("cp /opt/panchang-android/app/build/outputs/apk/debug/app-debug.apk /opt/panchang/static/panchang.apk && chmod 644 /opt/panchang/static/panchang.apk")
    sftp = ssh.open_sftp()
    sftp.get("/opt/panchang-android/app/build/outputs/apk/debug/app-debug.apk", "panchang.apk")
    sftp.close()
    print("panchang.apk downloaded successfully to g:\\panchange\\panchang.apk!")

ssh.close()
