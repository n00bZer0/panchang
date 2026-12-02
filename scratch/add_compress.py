# -*- coding: utf-8 -*-
with open("app.py", "r", encoding="utf-8") as f:
    text = f.read()

if "from flask_compress import Compress" not in text:
    text = text.replace("from flask import Flask", "from flask import Flask\ntry:\n    from flask_compress import Compress\nexcept ImportError:\n    Compress = None\n", 1)

if "if Compress:" not in text:
    target = 'app = Flask(__name__, template_folder="templates")'
    replacement = target + '\nif Compress:\n    Compress(app)'
    text = text.replace(target, replacement, 1)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Added Flask-Compress support to app.py")
