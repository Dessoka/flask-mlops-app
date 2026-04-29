from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask ML App is running!"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    return jsonify({"prediction": "success", "input": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    