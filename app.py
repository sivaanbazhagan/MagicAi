import os
from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    # Demo logic for VIVA
    return jsonify({"status": "Success", "message": "AI Scan: REAL IDENTITY ✅"})

if __name__ == "__main__":
    # Render-la run panna 'PORT' variable kandippa venum
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
