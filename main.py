from flask import Flask, jsonify
from datetime import datetime
from zoneinfo import ZoneInfo

app = Flask(__name__)

def get_time():
    return datetime.now(ZoneInfo("America/Phoenix"))

@app.route("/clock/hours")
def hours():
    return jsonify(format(get_time().hour, "05b"))

@app.route("/clock/minutes")
def minutes():
    return jsonify(format(get_time().minute, "06b"))

@app.route("/clock/seconds")
def seconds():
    return jsonify(format(get_time().second, "06b"))

@app.route("/")
def home():
    return "H3persblapi is running!"
