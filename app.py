import os
from bottle import Bottle, run, template, request, redirect

app = Bottle()
#/home/nlaudino/mysite/bottle_app.py
# Lista de tarefas (em memória)
todolist = []
TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), 'templates')

@app.route('/')
def index():
    #return template('index', todos=todolist)
    return template('index', todos=todolist, template_lookup=[TEMPLATES_DIR])

@app.post('/add')
def add():
    task = request.forms.get('task')
    if task:
        todolist.append(task)
    redirect('/')

@app.post('/delete')
def delete():
    task = request.forms.get('task')
    if task in todolist:
        todolist.remove(task)
    redirect('/')

if __name__ == '__main__':
    run(app, host='localhost', port=8080, debug=True)

