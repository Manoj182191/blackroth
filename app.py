from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Docker working 🚀"

app.run(host="0.0.0.0", port=5000)
