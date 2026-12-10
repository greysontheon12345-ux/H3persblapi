
from flask import Flask, Response
from datetime import datetime
from zoneinfo import ZoneInfo

app = Flask(__name__)

def get_time():
    return datetime.now(ZoneInfo("America/Phoenix"))

@app.route("/")
def home():
    return "H3persblapi is running!"

@app.route("/clock/hours")
def hours():
    value = format(get_time().hour, "05b")
    return Response(value, mimetype="text/plain")

@app.route("/clock/minutes")
def minutes():
    value = format(get_time().minute, "06b")
    return Response(value, mimetype="text/plain")

@app.route("/clock/seconds")
def seconds():
    value = format(get_time().second, "06b")
    return Response(value, mimetype="text/plain")
