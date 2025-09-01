<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Ma Todo List</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <div class="container">
        <h1>Ma Todo List</h1>

        <form class="add-form" action="/add" method="post">
            <input name="task" placeholder="Nouvelle tâche" required>
            <button type="submit">➕ Ajouter</button>
        </form>

        <ul class="task-list">
            % for t in todos:
                <li class="task-item">
                    <span>{{t}}</span>
                    <form action="/delete" method="post">
                        <input type="hidden" name="task" value="{{t}}">
                        <button type="submit" class="delete-btn">🗑 Supprimer</button>
                    </form>
                </li>
            % end
            % if len(todos) == 0:
                <li class="empty">Aucune tâche pour l’instant</li>
            % end
        </ul>
    </div>
</body>
</html>

