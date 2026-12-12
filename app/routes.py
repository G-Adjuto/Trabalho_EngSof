"""Rotas HTTP (API JSON e página inicial)."""
import math

from flask import Blueprint, jsonify, render_template, request

from .db import get_db

bp = Blueprint("estagios", __name__)

MODALIDADES = {"presencial", "hibrido", "remoto"}
STATUS = ["interessado", "candidatado", "entrevista", "aprovado", "reprovado"]


def erro(mensagem, codigo=400):
    return jsonify({"erro": mensagem}), codigo


def vaga_existe(vaga_id):
    return get_db().execute("SELECT 1 FROM vagas WHERE id = ?", (vaga_id,)).fetchone() is not None


@bp.get("/")
def home():
    return render_template("index.html", status=STATUS)


@bp.get("/saude")
def saude():
    return jsonify({"status": "ok"})


# ---------- Vagas (RF01, RF02, RF03) ----------
@bp.post("/api/vagas")
def criar_vaga():
    dados = request.get_json(silent=True) or {}
    obrigatorios = ["titulo", "empresa", "area", "modalidade", "cidade"]
    if not isinstance(dados, dict):
        return erro("Corpo da requisição deve ser um objeto JSON")
    textos = ["titulo", "empresa", "area", "modalidade", "cidade"]
    if any(c in dados and not isinstance(dados[c], str) for c in textos):
        return erro("Os campos de texto devem ser strings")
    faltando = [c for c in obrigatorios if not str(dados.get(c, "")).strip()]
    if faltando:
        return erro(f"Campos obrigatórios ausentes: {', '.join(faltando)}")
    if dados["modalidade"] not in MODALIDADES:
        return erro("Modalidade deve ser presencial, hibrido ou remoto")
    try:
        remuneracao = float(dados.get("remuneracao", 0))
    except (TypeError, ValueError):
        return erro("Remuneração deve ser numérica")
    if not math.isfinite(remuneracao):
        return erro("Remuneração deve ser um número finito")
    if remuneracao < 0:
        return erro("Remuneração não pode ser negativa")

    db = get_db()
    cur = db.execute(
        "INSERT INTO vagas (titulo, empresa, area, modalidade, cidade, remuneracao, descricao) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            dados["titulo"].strip(),
            dados["empresa"].strip(),
            dados["area"].strip(),
            dados["modalidade"],
            dados["cidade"].strip(),
            remuneracao,
            str(dados.get("descricao", "")).strip(),
        ),
    )
    db.commit()
    return jsonify(buscar_vaga(cur.lastrowid)), 201


def buscar_vaga(vaga_id):
    linha = get_db().execute("SELECT * FROM vagas WHERE id = ?", (vaga_id,)).fetchone()
    return dict(linha) if linha else None


@bp.get("/api/vagas")
def listar_vagas():
    sql = "SELECT * FROM vagas WHERE 1=1"
    params = []
    q = request.args.get("q", "").strip()
    if q:
        sql += " AND (titulo LIKE ? OR empresa LIKE ? OR descricao LIKE ?)"
        params += [f"%{q}%"] * 3
    for campo in ("area", "cidade"):
        valor = request.args.get(campo, "").strip()
        if valor:
            sql += f" AND {campo} = ? COLLATE NOCASE"
            params.append(valor)
    modalidade = request.args.get("modalidade", "").strip()
    if modalidade:
        sql += " AND modalidade = ?"
        params.append(modalidade)
    minimo = request.args.get("remuneracao_min", "").strip()
    if minimo:
        try:
            params.append(float(minimo))
        except ValueError:
            return erro("remuneracao_min deve ser numérico")
        sql += " AND remuneracao >= ?"
    sql += " ORDER BY id DESC"
    linhas = get_db().execute(sql, params).fetchall()
    return jsonify([dict(linha) for linha in linhas])


@bp.get("/api/vagas/<int:vaga_id>")
def detalhar_vaga(vaga_id):
    vaga = buscar_vaga(vaga_id)
    if vaga is None:
        return erro("Vaga não encontrada", 404)
    return jsonify(vaga)


@bp.delete("/api/vagas/<int:vaga_id>")
def excluir_vaga(vaga_id):
    if not vaga_existe(vaga_id):
        return erro("Vaga não encontrada", 404)
    db = get_db()
    db.execute("DELETE FROM vagas WHERE id = ?", (vaga_id,))
    db.commit()
    return "", 204


# ---------- Favoritos (RF04) ----------
@bp.post("/api/favoritos/<int:vaga_id>")
def favoritar(vaga_id):
    if not vaga_existe(vaga_id):
        return erro("Vaga não encontrada", 404)
    db = get_db()
    db.execute("INSERT OR IGNORE INTO favoritos (vaga_id) VALUES (?)", (vaga_id,))
    db.commit()
    return jsonify({"vaga_id": vaga_id, "favorita": True}), 201


@bp.delete("/api/favoritos/<int:vaga_id>")
def desfavoritar(vaga_id):
    db = get_db()
    db.execute("DELETE FROM favoritos WHERE vaga_id = ?", (vaga_id,))
    db.commit()
    return "", 204


@bp.get("/api/favoritos")
def listar_favoritos():
    linhas = get_db().execute(
        "SELECT v.* FROM vagas v JOIN favoritos f ON f.vaga_id = v.id ORDER BY v.id DESC"
    ).fetchall()
    return jsonify([dict(linha) for linha in linhas])


# ---------- Candidaturas (RF05, RF06) ----------
@bp.post("/api/candidaturas")
def criar_candidatura():
    dados = request.get_json(silent=True) or {}
    vaga_id = dados.get("vaga_id")
    if type(vaga_id) is not int:
        return erro("vaga_id é obrigatório e deve ser inteiro")
    if not vaga_existe(vaga_id):
        return erro("Vaga não encontrada", 404)
    status = dados.get("status", "interessado")
    if status not in STATUS:
        return erro(f"Status inválido. Use: {', '.join(STATUS)}")
    db = get_db()
    if db.execute("SELECT 1 FROM candidaturas WHERE vaga_id = ?", (vaga_id,)).fetchone():
        return erro("Já existe candidatura para esta vaga", 409)
    cur = db.execute(
        "INSERT INTO candidaturas (vaga_id, status, anotacoes) VALUES (?, ?, ?)",
        (vaga_id, status, str(dados.get("anotacoes", ""))),
    )
    db.commit()
    return jsonify(buscar_candidatura(cur.lastrowid)), 201


def buscar_candidatura(cand_id):
    linha = get_db().execute("SELECT * FROM candidaturas WHERE id = ?", (cand_id,)).fetchone()
    return dict(linha) if linha else None


@bp.patch("/api/candidaturas/<int:cand_id>")
def atualizar_candidatura(cand_id):
    if buscar_candidatura(cand_id) is None:
        return erro("Candidatura não encontrada", 404)
    dados = request.get_json(silent=True) or {}
    campos, params = [], []
    if "status" in dados:
        if dados["status"] not in STATUS:
            return erro(f"Status inválido. Use: {', '.join(STATUS)}")
        campos.append("status = ?")
        params.append(dados["status"])
    if "anotacoes" in dados:
        campos.append("anotacoes = ?")
        params.append(str(dados["anotacoes"]))
    if not campos:
        return erro("Informe status e/ou anotacoes")
    campos.append("atualizada_em = CURRENT_TIMESTAMP")
    db = get_db()
    db.execute(f"UPDATE candidaturas SET {', '.join(campos)} WHERE id = ?", params + [cand_id])
    db.commit()
    return jsonify(buscar_candidatura(cand_id))


@bp.get("/api/candidaturas")
def listar_candidaturas():
    sql = (
        "SELECT c.*, v.titulo, v.empresa FROM candidaturas c "
        "JOIN vagas v ON v.id = c.vaga_id"
    )
    params = []
    status = request.args.get("status", "").strip()
    if status:
        sql += " WHERE c.status = ?"
        params.append(status)
    sql += " ORDER BY c.atualizada_em DESC, c.id DESC"
    linhas = get_db().execute(sql, params).fetchall()
    return jsonify([dict(linha) for linha in linhas])
