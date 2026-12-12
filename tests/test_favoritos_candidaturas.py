def test_favoritar_e_listar(client, criar_vaga):
    vaga = criar_vaga()
    assert client.post(f"/api/favoritos/{vaga['id']}").status_code == 201
    assert client.post(f"/api/favoritos/{vaga['id']}").status_code == 201  # idempotente
    favoritos = client.get("/api/favoritos").get_json()
    assert [v["id"] for v in favoritos] == [vaga["id"]]


def test_favoritar_vaga_inexistente(client):
    assert client.post("/api/favoritos/42").status_code == 404


def test_desfavoritar(client, criar_vaga):
    vaga = criar_vaga()
    client.post(f"/api/favoritos/{vaga['id']}")
    assert client.delete(f"/api/favoritos/{vaga['id']}").status_code == 204
    assert client.get("/api/favoritos").get_json() == []


def test_criar_candidatura_status_padrao(client, criar_vaga):
    vaga = criar_vaga()
    r = client.post("/api/candidaturas", json={"vaga_id": vaga["id"]})
    assert r.status_code == 201
    assert r.get_json()["status"] == "interessado"


def test_criar_candidatura_validacoes(client, criar_vaga):
    vaga = criar_vaga()
    assert client.post("/api/candidaturas", json={}).status_code == 400
    assert client.post("/api/candidaturas", json={"vaga_id": 99}).status_code == 404
    assert client.post("/api/candidaturas", json={"vaga_id": vaga["id"], "status": "x"}).status_code == 400
    assert client.post("/api/candidaturas", json={"vaga_id": vaga["id"]}).status_code == 201
    assert client.post("/api/candidaturas", json={"vaga_id": vaga["id"]}).status_code == 409


def test_atualizar_status_e_anotacoes(client, criar_vaga):
    vaga = criar_vaga()
    cand = client.post("/api/candidaturas", json={"vaga_id": vaga["id"]}).get_json()
    r = client.patch(f"/api/candidaturas/{cand['id']}", json={"status": "entrevista", "anotacoes": "Dia 10"})
    assert r.status_code == 200
    assert r.get_json()["status"] == "entrevista"
    assert r.get_json()["anotacoes"] == "Dia 10"


def test_atualizar_candidatura_erros(client, criar_vaga):
    vaga = criar_vaga()
    cand = client.post("/api/candidaturas", json={"vaga_id": vaga["id"]}).get_json()
    assert client.patch("/api/candidaturas/99", json={"status": "aprovado"}).status_code == 404
    assert client.patch(f"/api/candidaturas/{cand['id']}", json={"status": "x"}).status_code == 400
    assert client.patch(f"/api/candidaturas/{cand['id']}", json={}).status_code == 400


def test_listar_candidaturas_com_filtro(client, criar_vaga):
    a, b = criar_vaga(), criar_vaga(titulo="Outra")
    ca = client.post("/api/candidaturas", json={"vaga_id": a["id"]}).get_json()
    client.post("/api/candidaturas", json={"vaga_id": b["id"]})
    client.patch(f"/api/candidaturas/{ca['id']}", json={"status": "aprovado"})
    todas = client.get("/api/candidaturas").get_json()
    assert len(todas) == 2
    aprovadas = client.get("/api/candidaturas?status=aprovado").get_json()
    assert len(aprovadas) == 1 and aprovadas[0]["titulo"] == a["titulo"]
