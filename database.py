import sqlite3
from pathlib import Path
from flask import g

DATABASE = Path(__file__).with_name("taskflow.db")


def get_db():
    """Retorna uma conexão SQLite por contexto de aplicação."""
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


def init_db():
    """Cria a tabela de tarefas caso ela ainda não exista."""
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL DEFAULT '',
            priority TEXT NOT NULL DEFAULT 'Média',
            status TEXT NOT NULL DEFAULT 'A Fazer'
        )
        """
    )
    db.commit()


def close_db(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()
