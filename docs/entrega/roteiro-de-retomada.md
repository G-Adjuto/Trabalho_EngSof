# Roteiro de retomada (handover)

Guia para outra pessoa assumir o sistema sem precisar do autor.

## 1. Subir o ambiente (5 minutos)

```bash
git clone <url-do-repositorio>
cd estagiohub
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest                           # deve passar
flask --app wsgi run             # abre em http://127.0.0.1:5000
```

O banco `estagiohub.sqlite3` é criado automaticamente na primeira execução. Para usar outro arquivo: variável de ambiente `ESTAGIOHUB_DB`.

## 2. Mapa do código

| Caminho | Responsabilidade |
|---|---|
| `app/__init__.py` | Fábrica `create_app` |
| `app/db.py` | Conexão e esquema do SQLite |
| `app/routes.py` | Endpoints da API e página inicial |
| `app/templates/index.html` | Interface (busca e quadro) |
| `tests/` | Testes automatizados |
| `docs/` | Diagramas, requisitos, ADRs, plano de gestão, entrega |

## 3. Fluxo de trabalho

1. Escolher uma issue do quadro.
2. Criar branch `feature/<nome>`.
3. Escrever o teste, implementar, rodar `pytest`.
4. Abrir pull request com `Closes #n`.
5. Mesclar quando o pipeline estiver verde.

## 4. Próximos passos recomendados (backlog)

1. **RF09 Contas de usuário:** reavaliar o banco (ADR-003) e adicionar autenticação.
2. **RF10 Lembretes:** exige agendador e envio de e-mail.
3. **RF12 Métricas do funil:** consulta agregada sobre `candidaturas`.

## 5. Pontos de atenção

- Não há autenticação: não publicar em ambiente aberto com dados reais.
- O modo `debug=True` em `wsgi.py` é só para desenvolvimento.
- O arquivo `.sqlite3` está no `.gitignore` e não deve ser versionado.
