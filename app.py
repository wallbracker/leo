from flask import Flask, request, jsonify
from flask_cors import CORS   # 👈 Import
import pyautogui
import time

app = Flask(__name__)
CORS(app)   # 👈 Enable CORS for all routes

@app.route("/run", methods=["POST"])
def run_autotype():
    data = request.get_json()
    text = data.get("text", "")

    time.sleep(5)
    pyautogui.write(text, interval=0.05)

    return jsonify({"message": "Autotyping started!"})

if __name__ == "__main__":
    app.run(debug=True)
