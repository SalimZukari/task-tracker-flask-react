from flask import Flask, jsonify, request, abort
from flask_cors import CORS  # Handle Cross-Origin Requests
import csv
import os

app = Flask(__name__)
CORS(app)  # Allow React to connect
# Tasks are stored in a CSV file next to this script
TASK_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.csv")

# Initialize CSV
if not os.path.exists(TASK_FILE):
    with open(TASK_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["task", "status"])

# API Endpoints
@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    tasks = []
    with open(TASK_FILE, 'r') as f:
        reader = csv.reader(f)
        next(reader)  # Skip header
        for row in reader:
            if len(row) == 2:
                tasks.append({"task": row[0], "status": row[1] == "True"})
    return jsonify(tasks)

@app.route('/api/tasks', methods=['POST'])
def add_task():
    task = (request.get_json(silent=True) or {}).get('task', '').strip()
    if not task:
        abort(400)
    with open(TASK_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([task, "False"])
    return jsonify({"success": True}), 201

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    tasks = []
    with open(TASK_FILE, 'r') as f:
        reader = csv.reader(f)
        tasks = list(reader)
    
    if task_id >= len(tasks) - 1:  # Subtract 1 for header
        abort(404)
    
    tasks[task_id + 1][1] = "True"  # +1 to skip header
    
    with open(TASK_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(tasks)
    
    return jsonify({"success": True})

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    tasks = []
    with open(TASK_FILE, 'r') as f:
        reader = csv.reader(f)
        tasks = list(reader)
    
    if task_id >= len(tasks) - 1:
        abort(404)
    
    del tasks[task_id + 1]
    
    with open(TASK_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(tasks)
    
    return jsonify({"success": True})

if __name__ == '__main__':
    app.run(debug=True, port=5000)




