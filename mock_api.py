from flask import Flask, jsonify

app = Flask(__name__)

STUDENTS = [
    {"name": "Asha", "score": 78}, {"name": "Ravi", "score": 91},
    {"name": "Meena", "score": 65}, {"name": "Karthik", "score": 84},
    {"name": "Sneha", "score": 72}, {"name": "Imran", "score": 55},
    {"name": "Divya", "score": 88}, {"name": "Arjun", "score": 69},
]

@app.route("/students")
def students():
    return jsonify(STUDENTS)

if __name__ == "__main__":
    app.run(port=5000)