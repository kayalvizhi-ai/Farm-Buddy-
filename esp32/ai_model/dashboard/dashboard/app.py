from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    return """
    <html>
    <head>
        <title>Farm Buddy Dashboard</title>
    </head>

    <body>
        <h1>🌱 FARM BUDDY</h1>

        <h2>Smart Agriculture Monitoring</h2>

        <h3>Drone Monitoring</h3>
        <p>Aerial Crop Analysis</p>

        <h3>Rover Monitoring</h3>
        <p>Ground-Level Crop Inspection</p>

        <h3>Soil Monitoring</h3>
        <p>Soil Moisture Detection through ESP32</p>

        <h3>AI Monitoring</h3>
        <p>Crop Disease, Pest and Weed Detection</p>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
