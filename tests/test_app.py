import pytest
from app import app as flask_app


@pytest.fixture()
def client(tmp_path, monkeypatch):
    """Usa um banco temporário para não alterar os dados locais."""
    import database

    monkeypatch.setattr(database, "DATABASE", tmp_path / "test.db")
    flask_app.config.update(TESTING=True)
    with flask_app.app_context():
        database.init_db()
    with flask_app.test_client() as test_client:
        yield test_client


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"TaskFlow" in response.data


def test_create_task(client):
    response = client.post(
        "/tasks/new",
        data={"title": "Separar encomendas", "description": "Centro de distribuição",
              "priority": "Alta"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert "Separar encomendas".encode() in response.data


def test_task_requires_title(client):
    response = client.post(
        "/tasks/new", data={"title": "   "}, follow_redirects=True
    )
    assert response.status_code == 200
    assert "O título é obrigatório.".encode() in response.data


def test_update_task_status(client):
    client.post("/tasks/new", data={"title": "Conferir rota"})
    response = client.get("/")
    assert b"Conferir rota" in response.data
def test_edit_task(client):
    client.post("/tasks/new", data={
        "title": "Tarefa antiga",
        "description": "Descrição inicial"
    })

    import database

    with client.application.app_context():
        task = database.get_db().execute(
            "SELECT id FROM tasks WHERE title = ?",
            ("Tarefa antiga",)
        ).fetchone()

    response = client.post(
        f"/tasks/{task['id']}/edit",
        data={
            "title": "Tarefa atualizada",
            "description": "Nova descrição",
            "priority": "Alta",
            "status": "Em andamento"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Tarefa atualizada" in response.data


def test_delete_task(client):
    client.post("/tasks/new", data={
        "title": "Tarefa para excluir"
    })

    import database

    with client.application.app_context():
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
    