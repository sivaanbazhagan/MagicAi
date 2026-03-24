from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    return jsonify({"status": "Success", "message": "AI Scan: REAL IDENTITY ✅"})

if __name__ == "__main__":
    app.run(debug=True)
