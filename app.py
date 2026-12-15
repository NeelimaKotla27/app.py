from flask import Flask, jsonify

app=Flask(__name__)

# Student information
students = [
	{"id": 1, "name": "Neelima", "branch": "CSE"},
	{"id": 2, "name": "Vijaya", "branch": "ECE"},
	{"id": 3, "name": "Keerthana", "branch": "IT"},
]

# Web service
@app.route('/students',methods=['GET'])
def get_students():
	return jsonify(students)

@app.route('/')
def home():
	return "Welcome to Student web Service"

if __name__ == '__main__':
	app.run(host='0.0.0.0',port=5000)