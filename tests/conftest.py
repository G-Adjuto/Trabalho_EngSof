import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app({"DATABASE": str(tmp_path / "teste.sqlite3"), "TESTING": True})
    return app.test_client()


@pytest.fixture
def vaga_payload():
    return {
        "titulo": "Estágio em Desenvolvimento Backend",
        "empresa": "Acme Tech",
        "area": "Backend",
        "modalidade": "remoto",
        "cidade": "Brasília",
        "remuneracao": 2000,
        "descricao": "Python e APIs REST",
    }


@pytest.fixture
def criar_vaga(client, vaga_payload):
    def _criar(**alteracoes):
        resposta = client.post("/api/vagas", json={**vaga_payload, **alteracoes})
        assert resposta.status_code == 201
        return resposta.get_json()

    return _criar
