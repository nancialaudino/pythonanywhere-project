import os
from bottle import Bottle, run, template, request, redirect, static_file

app = Bottle()

# Lista de tarefas (em memória)
todolist = []
TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), 'templates')

@app.route('/')
def index():
    return template('index', todos=todolist, template_lookup=[TEMPLATES_DIR])

# rota para arquivos estáticos
@app.route('/static/<filename>')
def server_static(filename):
    return static_file(filename, root='./static')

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

# Somente rodar servidor local se o script for executado diretamente
if __name__ == '__main__':
    run(app, host='localhost', port=8080, debug=True)

