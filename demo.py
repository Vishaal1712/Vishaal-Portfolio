'''
from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

# Load projects
def load_projects():
    with open("data/projects.json", "r", encoding="utf-8") as f:
        return json.load(f)

# Load certificates
def load_certificates():
    with open("data/certificates.json", "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def home():
    projects = load_projects()
    certificates = load_certificates()
    return render_template("index.html", projects=projects, certificates=certificates)

# Optional API routes
@app.route("/api/projects")
def api_projects():
    return jsonify(load_projects())

@app.route("/api/certificates")
def api_certificates():
    return jsonify(load_certificates())

if __name__ == "__main__":
    app.run(debug=True)

'''