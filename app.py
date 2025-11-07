from flask import Flask, render_template, request, jsonify, redirect, url_for
from database import TaskDatabase
import os

app = Flask(__name__)
db = TaskDatabase()

@app.route('/')
def index():
    """Pagina principală"""
    return render_template('index.html')

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Obține toate task-urile"""
    filter_type = request.args.get('filter', 'all')
    search_query = request.args.get('search', '')

    if search_query:
        tasks = db.search_tasks(search_query)
    else:
        tasks = db.get_all_tasks()

    # Filtrare
    if filter_type == 'active':
        tasks = [t for t in tasks if not t['completed']]
    elif filter_type == 'completed':
        tasks = [t for t in tasks if t['completed']]

    return jsonify(tasks)

@app.route('/api/tasks', methods=['POST'])
def add_task():
    """Adaugă un task nou"""
    data = request.json
    description = data.get('description', '').strip()
    priority = data.get('priority', 'normal')
    category = data.get('category', 'general')

    if not description:
        return jsonify({'error': 'Descrierea nu poate fi goală'}), 400

    task_id = db.add_task(description, priority, category)
    return jsonify({'id': task_id, 'message': 'Task adăugat cu succes'}), 201

@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Obține un task specific"""
    task = db.get_task_by_id(task_id)
    if task:
        return jsonify(task)
    return jsonify({'error': 'Task nu a fost găsit'}), 404

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Actualizează un task"""
    data = request.json
    description = data.get('description', '').strip()
    priority = data.get('priority', 'normal')
    category = data.get('category', 'general')

    if not description:
        return jsonify({'error': 'Descrierea nu poate fi goală'}), 400

    success = db.update_task(task_id, description, priority, category)
    if success:
        return jsonify({'message': 'Task actualizat cu succes'})
    return jsonify({'error': 'Task nu a fost găsit'}), 404

@app.route('/api/tasks/<int:task_id>/toggle', methods=['POST'])
def toggle_task(task_id):
    """Toggle status task (completat/incomplet)"""
    data = request.json
    completed = data.get('completed', False)

    if completed:
        success = db.complete_task(task_id)
    else:
        success = db.uncomplete_task(task_id)

    if success:
        return jsonify({'message': 'Status actualizat cu succes'})
    return jsonify({'error': 'Task nu a fost găsit'}), 404

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Șterge un task"""
    success = db.delete_task(task_id)
    if success:
        return jsonify({'message': 'Task șters cu succes'})
    return jsonify({'error': 'Task nu a fost găsit'}), 404

@app.route('/api/tasks/completed', methods=['DELETE'])
def delete_completed():
    """Șterge toate task-urile finalizate"""
    count = db.delete_completed_tasks()
    return jsonify({'message': f'{count} task-uri șterse', 'count': count})

@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Obține statistici"""
    stats = db.get_statistics()
    return jsonify(stats)

if __name__ == '__main__':
    # Creează directorul pentru template-uri dacă nu există
    if not os.path.exists('templates'):
        os.makedirs('templates')
    if not os.path.exists('static'):
        os.makedirs('static')

    app.run(debug=True, host='127.0.0.1', port=5000)
