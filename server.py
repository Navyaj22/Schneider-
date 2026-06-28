# ============================================================
#  TANFINET — Backend Server  (server.py)
#  Receives sensor data, stores alerts, serves dashboard
# ============================================================
#
#  HOW TO RUN:
#  1. Install Flask (only once):
#       pip install flask flask-cors
#  2. Run this file:
#       python server.py
#  3. Server starts at:  http://localhost:5000
#  4. Open dashboard.html in your browser (separate tab)
#
#  HOW IT WORKS:
#  ┌─────────────┐    POST /alert    ┌────────────┐    GET /alerts    ┌───────────┐
#  │ Sensor Node │ ───────────────► │   server   │ ◄──────────────── │ Dashboard │
#  │ (or simulator│                  │  (this file│                   │  (browser)│
#  └─────────────┘                  └────────────┘                   └───────────┘
#
# ============================================================

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import random

app = Flask(__name__)
CORS(app)  # allows dashboard (different file) to talk to this server

# In-memory storage — holds the last 50 alerts
# (In production you'd use a database like SQLite or PostgreSQL)
alert_store = []
MAX_ALERTS = 50

# ── Sensor node positions (same as your GIS heatmap) ──
SENSOR_NODES = {
    "NODE-01": {"location": "Central Underpass",     "lat": 13.0785, "lng": 80.2650, "risk": 87},
    "NODE-02": {"location": "Egmore Road Crossing",  "lat": 13.0640, "lng": 80.2520, "risk": 72},
    "NODE-03": {"location": "T.Nagar Junction",      "lat": 13.0450, "lng": 80.2400, "risk": 91},
    "NODE-04": {"location": "Anna Salai Metro Zone", "lat": 13.0380, "lng": 80.2370, "risk": 95},
    "NODE-05": {"location": "Guindy Const. Zone",    "lat": 13.0310, "lng": 80.2300, "risk": 78},
    "NODE-06": {"location": "Guindy Railway Cross.", "lat": 13.0240, "lng": 80.2230, "risk": 83},
    "NODE-07": {"location": "Velachery Road",        "lat": 13.0120, "lng": 80.2180, "risk": 65},
    "NODE-08": {"location": "Velachery IT Corridor", "lat": 13.0060, "lng": 80.2160, "risk": 58},
}

# ── Threat classification rules ──
# (This mirrors the Edge AI classifier on the sensor node)
def classify_threat(rms, peak):
    """
    Simple rule-based classifier.
    In real deployment, this runs on the Raspberry Pi using TFLite.
    rms  = Root Mean Square of vibration (overall energy)
    peak = highest single vibration reading
    """
    if rms > 8.0 and peak > 12.0:
        return "EXCAVATOR",     3   # threat type, alert level
    elif rms > 5.0 and peak > 8.0:
        return "HEAVY_VEHICLE", 2
    elif rms > 3.0 and peak > 5.0:
        return "DRILLING",      3
    elif rms > 1.5 and peak > 3.0:
        return "FOOTSTEP",      1
    else:
        return "NORMAL",        0

# ============================================================
#  API ROUTES
# ============================================================

# ── POST /alert — Sensor node sends data here ──
@app.route('/alert', methods=['POST'])
def receive_alert():
    """
    Sensor node sends a JSON payload like:
    {
        "node_id":  "NODE-03",
        "rms":      7.4,
        "peak_x":   9.1,
        "peak_y":   8.3,
        "peak_z":   6.2,
        "lat":      13.0450,    (optional — use node's known position if missing)
        "lng":      80.2400
    }
    """
    data = request.get_json()

    if not data or 'node_id' not in data:
        return jsonify({"error": "Missing node_id"}), 400

    node_id = data['node_id']
    rms     = float(data.get('rms', 0))
    peak    = max(float(data.get('peak_x', 0)),
                  float(data.get('peak_y', 0)),
                  float(data.get('peak_z', 0)))

    # Classify the vibration
    threat_type, level = classify_threat(rms, peak)

    # Skip NORMAL readings — only store real threats
    if level == 0:
        return jsonify({"status": "normal", "message": "No threat detected"}), 200

    # Get node info (use payload lat/lng if provided, otherwise use stored coords)
    node_info = SENSOR_NODES.get(node_id, {})
    lat = float(data.get('lat', node_info.get('lat', 13.0450)))
    lng = float(data.get('lng', node_info.get('lng', 80.2400)))

    # Build alert record
    alert = {
        "id":          len(alert_store) + 1,
        "node_id":     node_id,
        "location":    node_info.get('location', 'Unknown'),
        "lat":         lat + (random.random()-0.5)*0.001,  # tiny jitter for visibility
        "lng":         lng + (random.random()-0.5)*0.001,
        "threat_type": threat_type,
        "level":       level,
        "rms":         round(rms, 2),
        "peak":        round(peak, 2),
        "confidence":  round(random.uniform(88, 99), 1),
        "timestamp":   datetime.now().isoformat(),
        "time_str":    datetime.now().strftime("%H:%M:%S"),
    }

    # Add to store (keep only last MAX_ALERTS)
    alert_store.insert(0, alert)
    if len(alert_store) > MAX_ALERTS:
        alert_store.pop()

    print(f"[ALERT] {node_id} | {threat_type} | Level {level} | RMS={rms}")

    return jsonify({"status": "alert_created", "alert": alert}), 201


# ── GET /alerts — Dashboard polls this every 2 seconds ──
@app.route('/alerts', methods=['GET'])
def get_alerts():
    """Returns the last 20 alerts as JSON"""
    return jsonify({
        "alerts": alert_store[:20],
        "total":  len(alert_store),
        "counts": {
            "critical": sum(1 for a in alert_store if a['level'] == 3),
            "warning":  sum(1 for a in alert_store if a['level'] == 2),
            "info":     sum(1 for a in alert_store if a['level'] == 1),
        }
    })


# ── GET /nodes — Dashboard fetches node status ──
@app.route('/nodes', methods=['GET'])
def get_nodes():
    """Returns all sensor node positions and status"""
    return jsonify({"nodes": [
        {"id": nid, **info, "status": "online"}
        for nid, info in SENSOR_NODES.items()
    ]})


# ── DELETE /alerts — Clear all alerts (for demo reset) ──
@app.route('/alerts', methods=['DELETE'])
def clear_alerts():
    alert_store.clear()
    print("[SYS] All alerts cleared")
    return jsonify({"status": "cleared"})


# ── GET / — Health check ──
@app.route('/', methods=['GET'])
def health():
    return jsonify({
        "system":  "TANFINET Backend",
        "status":  "running",
        "alerts":  len(alert_store),
        "version": "1.0"
    })


# ============================================================
#  START SERVER
# ============================================================
if __name__ == '__main__':
    print("\n" + "="*50)
    print("  TANFINET Backend Server")
    print("="*50)
    print("  Running at: http://localhost:5000")
    print("  Dashboard:  open dashboard.html in browser")
    print("  Simulator:  python simulate_sensor.py")
    print("="*50 + "\n")

    app.run(
        host='0.0.0.0',   # accept connections from any device on same network
        port=5000,
        debug=True         # shows errors clearly — turn off in production
    )
