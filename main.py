

from flask import Flask, jsonify
from datetime import datetime
from zoneinfo import ZoneInfo

app = Flask(__name__)

def get_time():
    return datetime.now(ZoneInfo("America/Phoenix"))

def binary8(number):
    return format(number, "08b")

@app.route("/")
def home():
    return "H3persblapi is running!"

@app.route("/clock/hours")
def hours():
    return jsonify({"hours": binary8(get_time().hour)})

@app.route("/clock/minutes")
def minutes():
    return jsonify({"minutes": binary8(get_time().minute)})

@app.route("/clock/seconds")
def seconds():
    return jsonify({"seconds": binary8(get_time().second)})
