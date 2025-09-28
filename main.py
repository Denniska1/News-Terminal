from flask import Flask, render_template_string, jsonify
import json

app = Flask(__name__)

# Paste your JSON here or load it from a file/API
DATA = [
    {"title":"Spanish Flash CPI y/y","country":"EUR","date":"2025-09-29T03:00:00-04:00","impact":"Medium","forecast":"3.1%","previous":"2.7%"},
    {"title":"Unemployment Claims","country":"USD","date":"2025-10-02T08:30:00-04:00","impact":"High","forecast":"229K","previous":"218K"},
    {"title":"Unemployment Rate","country":"USD","date":"2025-10-03T08:30:00-04:00","impact":"High","forecast":"4.3%","previous":"4.3%"},
    {"title":"Italian Monthly Unemployment Rate","country":"EUR","date":"2025-10-02T04:00:00-04:00","impact":"Low","forecast":"6.1%","previous":"6.0%"},
]

# HTML template (live updates with JavaScript fetch)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Live Economic Data</title>
    <style>
        body { font-family: Arial, sans-serif; background: #121212; color: #eee; }
        h1 { color: #00ffcc; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { border: 1px solid #444; padding: 10px; text-align: left; }
        th { background: #222; }
        tr:nth-child(even) { background: #1e1e1e; }
    </style>
</head>
<body>
    <h1>📊 Live Unemployment Data</h1>
    <table>
        <thead>
            <tr>
                <th>Title</th>
                <th>Country</th>
                <th>Date</th>
                <th>Impact</th>
                <th>Forecast</th>
                <th>Previous</th>
            </tr>
        </thead>
        <tbody id="data-table"></tbody>
    </table>

    <script>
        async function loadData() {
            const res = await fetch("/data");
            const events = await res.json();
            const tbody = document.getElementById("data-table");
            tbody.innerHTML = "";
            events.forEach(e => {
                let row = `
                    <tr>
                        <td>${e.title}</td>
                        <td>${e.country}</td>
                        <td>${e.date}</td>
                        <td>${e.impact}</td>
                        <td>${e.forecast}</td>
                        <td>${e.previous}</td>
                    </tr>`;
                tbody.innerHTML += row;
            });
        }
        loadData();
        setInterval(loadData, 60000); // refresh every 60s
    </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route("/data")
def get_data():
    # Only return unemployment-related events
    unemployment = [e for e in DATA if "unemployment" in e["title"].lower()]
    return jsonify(unemployment)

if __name__ == "__main__":
    app.run(debug=True)
