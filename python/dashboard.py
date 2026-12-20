
from flask import Flask, request, jsonify, render_template_string
from datetime import datetime

app = Flask(__name__)

alerts = []

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Railway Safety Dashboard</title>
<style>
body {
    font-family: Arial;
    background: #eef2ff;
    padding: 30px;
}
h1 { color: #4438bb; }
.card {
    background: white;
    padding: 20px;
    margin: 15px 0;
    border-radius: 12px;
}
.alert {
    color: #d62828;
    font-weight: bold;
}
</style>
</head>
<body>

<h1>Railway Track Safety Dashboard</h1>

<div class="card">
<h2>Latest Monitoring Status</h2>
<p>{{ status }}</p>
</div>

<div class="card">
<h2>Alerts</h2>
{% for item in alerts %}
<p class="alert">{{ item.time }} - {{ item.alert }}</p>
<p>Distance: {{ item.distance }} cm</p>
{% else %}
<p>No alerts received.</p>
{% endfor %}
</div>

<meta http-equiv="refresh" content="5">

</body>
</html>
"""

@app.route("/")
def home():

    status = "Monitoring active" if not alerts else "Alert received"

    return render_template_string(
        HTML,
        alerts=alerts[-20:][::-1],
        status=status
    )

@app.route("/alert", methods=["POST"])
def receive_alert():

    data = request.get_json()

    event = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "alert": data.get("alert", "Unknown"),
        "distance": data.get("distance", "N/A")
    }

    alerts.append(event)

    print("New alert:", event)

    return jsonify({"status": "received"})

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
    
