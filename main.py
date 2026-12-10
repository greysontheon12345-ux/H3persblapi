from flask import Flask, jsonify
from datetime import datetime
from zoneinfo import ZoneInfo

app = Flask(__name__)

def get_time():
    return datetime.now(ZoneInfo("America/Phoenix"))

@app.route("/clock/hours")
def hours():
    return format(get_time().second, "06b"), 200, {"Content-Type": "text/plain"}

@app.route("/clock/minutes")
def minutes():
    return jsonify(format(get_time().minute, "06b"))

@app.route("/clock/seconds")
def seconds():
    return jsonify(format(get_time().second, "06b"))

@app.route("/")
def home():
    return "H3persblapi is running!"
