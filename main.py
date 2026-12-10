
from flask import Flask, Response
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
    return Response(binary8(get_time().hour), mimetype="text/plain")

@app.route("/clock/minutes")
def minutes():
    return Response(binary8(get_time().minute), mimetype="text/plain")

@app.route("/clock/seconds")
def seconds():
    return Response(binary8(get_time().second), mimetype="text/plain")
