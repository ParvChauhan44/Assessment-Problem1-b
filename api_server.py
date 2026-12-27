from flask import Flask, jsonify

app = Flask(__name__)

#sample student test score data
students = [
    {"name":"Parv", "score":80},
    {"name":"Prince", "score":70},
    {"name":"Priya", "score":60},
    {"name":"Praveen", "score":90},
    {"name":"Prakasg", "score":30},
    {"name":"Prayas", "score":55},
]

# REST API endpoint
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

if __name__== "__main__":
    app.run(debug=True, port=5000)