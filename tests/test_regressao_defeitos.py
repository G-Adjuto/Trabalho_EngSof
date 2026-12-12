"""Testes de regressão dos defeitos DEF-001 a DEF-004 (ver docs/dossie-completo.md, U6)."""


def test_def001_titulo_nao_textual_retorna_400(client, vaga_payload):
    resposta = client.post("/api/vagas", json={**vaga_payload, "titulo": 123})
    assert resposta.status_code == 400


def test_def001_corpo_que_nao_e_objeto_retorna_400(client):
    resposta = client.post("/api/vagas", json=[1, 2])
    assert resposta.status_code == 400


def test_def002_remuneracao_nan_retorna_400(client, vaga_payload):
    corpo = '{"titulo":"a","empresa":"b","area":"c","modalidade":"remoto","cidade":"d","remuneracao":NaN}'
    resposta = client.post("/api/vagas", data=corpo, content_type="application/json")
    assert resposta.status_code == 400


def test_def003_vaga_id_booleano_e_rejeitado(client, criar_vaga):
    criar_vaga()
    resposta = client.post("/api/candidaturas", json={"vaga_id": True})
    assert resposta.status_code == 400


def test_def004_excluir_vaga_remove_candidatura_e_favorito(client, criar_vaga):
    vaga = criar_vaga()
    client.post(f"/api/favoritos/{vaga['id']}")
    client.post("/api/candidaturas", json={"vaga_id": vaga["id"]})
    assert client.delete(f"/api/vagas/{vaga['id']}").status_code == 204
    assert client.get(f"/api/vagas/{vaga['id']}").status_code == 404
    assert client.get("/api/favoritos").get_json() == []
    assert client.get("/api/candidaturas").get_json() == []


def test_def004_excluir_vaga_inexistente_retorna_404(client):
    assert client.delete("/api/vagas/999").status_code == 404
