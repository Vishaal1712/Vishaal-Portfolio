from flask import  Flask, render_template,jsonify
import json

app = Flask(__name__)

# def load_project():
#     with open("data/projects.json","r",encoding="utf-8") as f:
#         return json.load(f)
    
# def load_certificates():
#     with open('data/certificates.json','r',encoding='utf-8') as f:
#         return json.load(f) 
# @app.route('/')
# def home():
#     projects = load_project()
#     certificates = load_certificates()
#     return render_template('index.html',projects=projects,certificates=certificates)

# @app.route('/api/projects')
# def api_projects():
#     return jsonify(load_project())

# @app.route('/api/certificates')
# def api_certificates():
#     return jsonify(load_certificates())

@app.route('/')
def index():
    with open('data/projects.json') as f:
        projects = json.load(f)
    with open('data/certificates.json') as f:
        certificates = json.load(f)
    return render_template('index.html', projects=projects, certificates=certificates)

if __name__ == '__main__':
    app.run(debug=True)