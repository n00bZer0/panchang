# -*- coding: utf-8 -*-
import paramiko
import time
import os

VPS_HOST = "216.245.140.42"
VPS_PORT = 22
VPS_USER = "root"
VPS_PASS = "DbIE50EglKtx8QhDwpg4"

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect(VPS_HOST, port=VPS_PORT, username=VPS_USER, password=VPS_PASS, timeout=15)
print("Connected to VPS for Android Build!")

def run_cmd(cmd, desc=""):
    print(f"\n>> [{desc}] Running: {cmd[:120]}...")
    stdin, stdout, stderr = ssh.exec_command(cmd)
    exit_status = stdout.channel.recv_exit_status()
    out = stdout.read().decode().strip()
    err = stderr.read().decode().strip()
    if out:
        print("   STDOUT:", out[-400:])
    if err and exit_status != 0:
        print("   STDERR:", err[-400:])
    return exit_status, out

# 1. Install Java 17 and unzip/wget
run_cmd("apt-get update -y && apt-get install -y openjdk-17-jdk-headless unzip wget curl", "Install JDK 17")

# 2. Setup Android SDK
sdk_setup_script = """#!/bin/bash
set -e
export ANDROID_HOME=/opt/android-sdk
mkdir -p $ANDROID_HOME/cmdline-tools

if [ ! -d "$ANDROID_HOME/cmdline-tools/latest" ]; then
    cd /tmp
    if [ ! -f "cmdline-tools.zip" ]; then
        wget -q -O cmdline-tools.zip https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip
    fi
    unzip -q -o cmdline-tools.zip
    mv cmdline-tools $ANDROID_HOME/cmdline-tools/latest
fi

export PATH=$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools:$PATH
yes | sdkmanager --licenses > /dev/null 2>&1 || true
sdkmanager "platforms;android-34" "build-tools;34.0.0" > /dev/null 2>&1
echo "Android SDK setup complete!"
"""

sftp = ssh.open_sftp()
with sftp.file("/tmp/setup_sdk.sh", "w") as f:
    f.write(sdk_setup_script)
sftp.close()

run_cmd("bash /tmp/setup_sdk.sh", "Run Android SDK setup")

# 3. Create Android Project Structure
run_cmd("mkdir -p /opt/panchang-android/app/src/main/java/com/sanatan/panchang /opt/panchang-android/app/src/main/res/values /opt/panchang-android/app/src/main/res/drawable /opt/panchang-android/app/src/main/res/mipmap-xxhdpi", "Create Android Directories")

# Copy 512 icon as app icon
run_cmd("cp /opt/panchang/static/icon-512.png /opt/panchang-android/app/src/main/res/mipmap-xxhdpi/ic_launcher.png || true", "Copy icon")
run_cmd("cp /opt/panchang/static/icon-512.png /opt/panchang-android/app/src/main/res/drawable/ic_launcher.png || true", "Copy icon")

# AndroidManifest.xml
manifest_xml = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.sanatan.panchang">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />

    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher"
        android:supportsRtl="true"
        android:theme="@style/Theme.Panchang"
        android:usesCleartextTraffic="true">
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:configChanges="orientation|screenSize|keyboardHidden"
            android:theme="@style/Theme.Panchang">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
"""

# MainActivity.java
main_activity_java = """package com.sanatan.panchang;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.os.Bundle;
import android.view.KeyEvent;
import android.view.View;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.ProgressBar;
import android.widget.Toast;

public class MainActivity extends Activity {
    private WebView webView;
    private ProgressBar progressBar;
    private long backPressedTime = 0;

    @SuppressLint("SetJavaScriptEnabled")
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        // Layout creation in code
        android.widget.RelativeLayout layout = new android.widget.RelativeLayout(this);
        layout.setBackgroundColor(0xFF7A0C0C);

        webView = new WebView(this);
        progressBar = new ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal);
        progressBar.setMax(100);

        android.widget.RelativeLayout.LayoutParams webParams = new android.widget.RelativeLayout.LayoutParams(
                android.widget.RelativeLayout.LayoutParams.MATCH_PARENT,
                android.widget.RelativeLayout.LayoutParams.MATCH_PARENT);
        android.widget.RelativeLayout.LayoutParams progParams = new android.widget.RelativeLayout.LayoutParams(
                android.widget.RelativeLayout.LayoutParams.MATCH_PARENT, 8);

        layout.addView(webView, webParams);
        layout.addView(progressBar, progParams);
        setContentView(layout);

        // Configure WebView
        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setDatabaseEnabled(true);
        settings.setGeolocationEnabled(true);
        settings.setCacheMode(WebSettings.LOAD_DEFAULT);
        settings.setUseWideViewPort(true);
        settings.setLoadWithOverviewMode(true);
        settings.setUserAgentString(settings.getUserAgentString() + " SanatanPanchangApp/1.0");

        webView.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, String url) {
                if (url.startsWith("whatsapp:") || url.contains("api.whatsapp.com")) {
                    try {
                        android.content.Intent intent = new android.content.Intent(android.content.Intent.ACTION_VIEW, android.net.Uri.parse(url));
                        startActivity(intent);
                        return true;
                    } catch (Exception e) {
                        return false;
                    }
                }
                view.loadUrl(url);
                return true;
            }
        });

        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onProgressChanged(WebView view, int newProgress) {
                if (newProgress < 100) {
                    progressBar.setVisibility(View.VISIBLE);
                    progressBar.setProgress(newProgress);
                } else {
                    progressBar.setVisibility(View.GONE);
                }
            }
        });

        webView.loadUrl("http://216.245.140.42:5000/");
    }

    @Override
    public boolean onKeyDown(int keyCode, KeyEvent event) {
        if (keyCode == KeyEvent.KEYCODE_BACK) {
            if (webView.canGoBack()) {
                webView.goBack();
                return true;
            } else {
                if (backPressedTime + 2000 > System.currentTimeMillis()) {
                    finish();
                } else {
                    Toast.makeText(this, "बंद करने के लिए पुनः बैक दबाएं", Toast.LENGTH_SHORT).show();
                    backPressedTime = System.currentTimeMillis();
                }
                return true;
            }
        }
        return super.onKeyDown(keyCode, event);
    }
}
"""

# res/values/strings.xml
strings_xml = """<resources>
    <string name="app_name">सनातन पञ्चाङ्ग</string>
</resources>
"""

# res/values/styles.xml
styles_xml = """<resources>
    <style name="Theme.Panchang" parent="android:Theme.NoTitleBar">
        <item name="android:windowBackground">#7A0C0C</item>
        <item name="android:statusBarColor">#7A0C0C</item>
        <item name="android:navigationBarColor">#7A0C0C</item>
    </style>
</resources>
"""

# root build.gradle
root_build_gradle = """buildscript {
    repositories {
        google()
        mavenCentral()
    }
    dependencies {
        classpath 'com.android.tools.build:gradle:8.2.2'
    }
}

allprojects {
    repositories {
        google()
        mavenCentral()
    }
}
"""

# app/build.gradle
app_build_gradle = """plugins {
    id 'com.android.application'
}

android {
    namespace 'com.sanatan.panchang'
    compileSdk 34

    defaultConfig {
        applicationId "com.sanatan.panchang"
        minSdk 21
        targetSdk 34
        versionCode 1
        versionName "1.0.0"
    }

    buildTypes {
        release {
            minifyEnabled false
            signingConfig signingConfigs.debug
        }
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
}

dependencies {
}
"""

# settings.gradle
settings_gradle = """pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "PanchangApp"
include ':app'
"""

sftp = ssh.open_sftp()
with sftp.file("/opt/panchang-android/app/src/main/AndroidManifest.xml", "w") as f:
    f.write(manifest_xml)
with sftp.file("/opt/panchang-android/app/src/main/java/com/sanatan/panchang/MainActivity.java", "w") as f:
    f.write(main_activity_java)
with sftp.file("/opt/panchang-android/app/src/main/res/values/strings.xml", "w") as f:
    f.write(strings_xml)
with sftp.file("/opt/panchang-android/app/src/main/res/values/styles.xml", "w") as f:
    f.write(styles_xml)
with sftp.file("/opt/panchang-android/build.gradle", "w") as f:
    f.write(root_build_gradle)
with sftp.file("/opt/panchang-android/app/build.gradle", "w") as f:
    f.write(app_build_gradle)
with sftp.file("/opt/panchang-android/settings.gradle", "w") as f:
    f.write(settings_gradle)
sftp.close()

# 4. Download Gradle Wrapper & Compile APK
gradle_script = """#!/bin/bash
set -e
export ANDROID_HOME=/opt/android-sdk
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
export PATH=$JAVA_HOME/bin:$ANDROID_HOME/cmdline-tools/latest/bin:$PATH

cd /opt/panchang-android
if [ ! -f "gradlew" ]; then
    wget -q -O gradle.zip https://services.gradle.org/distributions/gradle-8.2-bin.zip
    unzip -q gradle.zip
    ./gradle-8.2/bin/gradle wrapper
    rm -rf gradle.zip gradle-8.2
fi

chmod +x gradlew
./gradlew assembleDebug
echo "BUILD SUCCESSFUL!"
"""

sftp = ssh.open_sftp()
with sftp.file("/tmp/build_apk.sh", "w") as f:
    f.write(gradle_script)
sftp.close()

run_cmd("bash /tmp/build_apk.sh", "Compiling Android APK with Gradle")

# 5. Copy built APK to static folder for direct download
run_cmd("cp /opt/panchang-android/app/build/outputs/apk/debug/app-debug.apk /opt/panchang/static/panchang.apk && chmod 644 /opt/panchang/static/panchang.apk", "Publish APK to Web Static")

# 6. Download APK to local machine
print("\n6. Downloading APK to local machine (g:\\panchange\\panchang.apk)...")
sftp = ssh.open_sftp()
sftp.get("/opt/panchang/static/panchang.apk", "panchang.apk")
sftp.close()

print("\nSUCCESS! APK compiled and downloaded locally to g:\\panchange\\panchang.apk!")
ssh.close()
