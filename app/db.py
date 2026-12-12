"""Acesso ao banco SQLite."""
import sqlite3

from flask import current_app, g

SCHEMA = """
CREATE TABLE IF NOT EXISTS vagas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    empresa TEXT NOT NULL,
    area TEXT NOT NULL,
    modalidade TEXT NOT NULL CHECK (modalidade IN ('presencial', 'hibrido', 'remoto')),
    cidade TEXT NOT NULL,
    remuneracao REAL NOT NULL DEFAULT 0,
    descricao TEXT NOT NULL DEFAULT '',
    criada_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS favoritos (
    vaga_id INTEGER PRIMARY KEY REFERENCES vagas(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS candidaturas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vaga_id INTEGER NOT NULL UNIQUE REFERENCES vagas(id) ON DELETE CASCADE,
    status TEXT NOT NULL DEFAULT 'interessado'
        CHECK (status IN ('interessado', 'candidatado', 'entrevista', 'aprovado', 'reprovado')),
    anotacoes TEXT NOT NULL DEFAULT '',
    atualizada_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    db.executescript(SCHEMA)
    db.commit()


def init_app(app):
    app.teardown_appcontext(close_db)
    with app.app_context():
        init_db()
