<!DOCTYPE html>
<html>
<head>
    <title>Todo List</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <h1>Ma Todo List</h1>
    <form action="/add" method="post">
        <input name="task" placeholder="Nouvelle tâche">
        <button type="submit">Ajouter</button>
    </form>
    <ul>
        % for t in todos:
            <li>
                {{t}}
                <form action="/delete" method="post" style="display:inline;">
                    <input type="hidden" name="task" value="{{t}}">
                    <button type="submit">Supprimer</button>
                </form>
            </li>
        % end
    </ul>
</body>
</html>

