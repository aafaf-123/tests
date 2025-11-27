from flask import Flask, render_template, request, redirect

from Controllers.tasksController import tasksController
from Models.tasks import Task
from Connection.Connection import connect

app = Flask(__name__)

@app.route('/')
def index():
    tasks = Task.select()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    task_text = request.form['task_text']
    Task.create(task=task_text, completed=False)
    return redirect('/')

@app.route('/task/delete/<int:id>' )
def delete_task(id):
    tasksController.delete(id)
    return redirect('/')

if __name__ == '__main__':
    # Создаем таблицы при запуске
    db = connect()
    db.create_tables([Task])
    app.run(debug=True)