def test_home_e_saude(client):
    assert client.get("/").status_code == 200
    assert client.get("/saude").get_json() == {"status": "ok"}


def test_criar_vaga_valida(client, vaga_payload):
    r = client.post("/api/vagas", json=vaga_payload)
    assert r.status_code == 201
    corpo = r.get_json()
    assert corpo["id"] == 1
    assert corpo["empresa"] == "Acme Tech"


def test_criar_vaga_sem_campos_obrigatorios(client):
    r = client.post("/api/vagas", json={"titulo": "Só título"})
    assert r.status_code == 400
    assert "empresa" in r.get_json()["erro"]


def test_criar_vaga_modalidade_invalida(client, vaga_payload):
    r = client.post("/api/vagas", json={**vaga_payload, "modalidade": "lua"})
    assert r.status_code == 400


def test_criar_vaga_remuneracao_invalida(client, vaga_payload):
    assert client.post("/api/vagas", json={**vaga_payload, "remuneracao": "abc"}).status_code == 400
    assert client.post("/api/vagas", json={**vaga_payload, "remuneracao": -1}).status_code == 400


def test_detalhar_vaga(client, criar_vaga):
    vaga = criar_vaga()
    assert client.get(f"/api/vagas/{vaga['id']}").get_json()["titulo"] == vaga["titulo"]
    assert client.get("/api/vagas/999").status_code == 404


def test_listar_sem_filtros(client, criar_vaga):
    criar_vaga()
    criar_vaga(titulo="Estágio em Dados", area="Dados")
    assert len(client.get("/api/vagas").get_json()) == 2


def test_busca_por_texto(client, criar_vaga):
    criar_vaga()
    criar_vaga(titulo="Estágio em Dados", descricao="Pandas e SQL", area="Dados")
    r = client.get("/api/vagas?q=pandas").get_json()
    assert [v["titulo"] for v in r] == ["Estágio em Dados"]


def test_filtros_area_cidade_modalidade_remuneracao(client, criar_vaga):
    criar_vaga()
    criar_vaga(titulo="QA Jr", area="Qualidade", cidade="São Paulo", modalidade="presencial", remuneracao=1200)
    assert len(client.get("/api/vagas?area=qualidade").get_json()) == 1
    assert len(client.get("/api/vagas?cidade=são paulo").get_json()) == 1
    assert len(client.get("/api/vagas?modalidade=remoto").get_json()) == 1
    assert len(client.get("/api/vagas?remuneracao_min=1500").get_json()) == 1
    assert client.get("/api/vagas?remuneracao_min=x").status_code == 400
