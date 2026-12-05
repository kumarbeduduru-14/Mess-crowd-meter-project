
from flask import Flask, render_template, request, redirect, url_for, jsonify
from datetime import datetime
from pathlib import Path
import json
import qrcode

app = Flask(__name__)

DATA_FILE = Path("crowd_data.json")
TOTAL_SEATS = 60

STATIC_DIR = Path(app.static_folder)
STATIC_DIR.mkdir(exist_ok=True)

def load_data():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text())
        except json.JSONDecodeError:
            pass
    return {"visitors": []}

def save_data(data):
    DATA_FILE.write_text(json.dumps(data, indent=2))

def get_status():
    data = load_data()
    occupied = sum(1 for v in data["visitors"] if v.get("inside"))
    available = max(0, TOTAL_SEATS - occupied)
    percent = round(occupied / TOTAL_SEATS * 100)
    return {
        "total": TOTAL_SEATS,
        "occupied": occupied,
        "available": available,
        "percent": percent,
        "updated": datetime.now().strftime("%I:%M:%S %p")
    }

def rush_prediction():
    hour = datetime.now().hour
    if 12 <= hour < 14 or 19 <= hour < 21:
        return "High", "Lunch/Dinner rush"
    elif 8 <= hour < 10 or 16 <= hour < 17:
        return "Medium", "Possible rush"
    return "Low", "Quiet period"

@app.route("/")
def home():
    return render_template(
        "index.html",
        status=get_status(),
        prediction=rush_prediction()
    )

@app.route("/checkin")
def checkin():
    name = request.args.get("name", "Guest").strip()
    data = load_data()

    for v in data["visitors"]:
        if v["name"].lower() == name.lower() and v["inside"]:
            return "Already checked in!"

    data["visitors"].append({
        "name": name,
        "inside": True,
        "checkin_time": datetime.now().isoformat()
    })
    save_data(data)
    return redirect(url_for("home"))

@app.route("/checkout")
def checkout():
    name = request.args.get("name", "Guest").strip()
    data = load_data()

    for v in reversed(data["visitors"]):
        if v["name"].lower() == name.lower() and v["inside"]:
            v["inside"] = False
            v["checkout_time"] = datetime.now().isoformat()
            save_data(data)
            return redirect(url_for("home"))

    return "No active check-in found!"

@app.route("/qr")
def qr_codes():
    checkin_url = request.host_url.rstrip("/") + "/checkin?name=Guest"
    checkout_url = request.host_url.rstrip("/") + "/checkout?name=Guest"

    qrcode.make(checkin_url).save(str(STATIC_DIR / "checkin.png"))
    qrcode.make(checkout_url).save(str(STATIC_DIR / "checkout.png"))

    return render_template(
        "qr.html",
        checkin_url=checkin_url,
        checkout_url=checkout_url
    )

@app.route("/api/status")
def api_status():
    status = get_status()
    level, message = rush_prediction()
    status.update({"rush": level, "prediction": message})
    return jsonify(status)

if __name__ == "__main__":
    app.run(debug=True)
