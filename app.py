from flask import Flask, render_template, request, jsonify
import json
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "data.json"

def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/save", methods=["POST"])
def save_entry():
    data = load_data()
    today = datetime.now().strftime("%Y-%m-%d")

    entry = request.json
    data[today] = entry

    save_data(data)
    return jsonify({"status": "ok"})

@app.route("/stats")
def stats():
    data = load_data()
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
