from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db

app = Flask(__name__)
app.config["SECRET_KEY"] = "troque-esta-chave-antes-de-publicar"

# Cria o banco e a tabela na primeira execução.
with app.app_context():
    init_db()


@app.route("/")
def index():
    """Lista tarefas e permite filtrar por status."""
    status = request.args.get("status", "Todas")
    db = get_db()
    if status in ("A Fazer", "Em Progresso", "Concluído"):
        tasks = db.execute(
            "SELECT * FROM tasks WHERE status = ? ORDER BY id DESC", (status,)
        ).fetchall()
    else:
        tasks = db.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
    return render_template("index.html", tasks=tasks, selected_status=status)


@app.route("/tasks/new", methods=["GET", "POST"])
def create_task():
    """Cadastra uma nova tarefa."""
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "Média")
        if not title:
            flash("O título é obrigatório.", "error")
            return render_template("task_form.html", task=None)
        if priority not in ("Baixa", "Média", "Alta"):
            priority = "Média"
        db = get_db()
        db.execute(
            "INSERT INTO tasks (title, description, priority, status) VALUES (?, ?, ?, ?)",
            (title, description, priority, "A Fazer"),
        )
        db.commit()
        flash("Tarefa criada com sucesso!", "success")
        return redirect(url_for("index"))
    return render_template("task_form.html", task=None)


@app.route("/tasks/<int:task_id>/edit", methods=["GET", "POST"])
def edit_task(task_id):
    """Edita os dados de uma tarefa existente."""
    db = get_db()
    task = db.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if task is None:
        flash("Tarefa não encontrada.", "error")
        return redirect(url_for("index"))
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "Média")
        status = request.form.get("status", "A Fazer")
        if not title:
            flash("O título é obrigatório.", "error")
            return render_template("task_form.html", task=task)
        if priority not in ("Baixa", "Média", "Alta"):
            priority = "Média"
        if status not in ("A Fazer", "Em Progresso", "Concluído"):
            status = "A Fazer"
        db.execute(
            """UPDATE tasks SET title = ?, description = ?, priority = ?, status = ?
               WHERE id = ?""",
            (title, description, priority, status, task_id),
        )
        db.commit()
        flash("Tarefa atualizada com sucesso!", "success")
        return redirect(url_for("index"))
    return render_template("task_form.html", task=task)


@app.post("/tasks/<int:task_id>/delete")
def delete_task(task_id):
    """Exclui uma tarefa."""
    db = get_db()
    db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    flash("Tarefa excluída.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
def test_edit_task_page_loads(client):
    client.post("/tasks/new", data={
        "title": "Tarefa para editar",
        "description": "Descrição inicial"
    })

    import database

    with flask_app.app_context():
        task = database.get_db().execute(
            "SELECT id FROM tasks WHERE title = ?",
            ("Tarefa para editar",)
        ).fetchone()

    response = client.get(f"/tasks/{task['id']}/edit")

    assert response.status_code == 200
    assert b"Tarefa para editar" in response.data


def test_delete_task(client):
    client.post("/tasks/new", data={
        "title": "Tarefa para excluir"
    })

    import database

    with flask_app.app_context():
        task = database.get_db().execute(
            "SELECT id FROM tasks WHERE title = ?",
            ("Tarefa para excluir",)
        ).fetchone()

    response = client.post(
        f"/tasks/{task['id']}/delete",
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Tarefa para excluir" not in response.data
    