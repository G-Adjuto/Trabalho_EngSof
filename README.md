# EstagioHub

Busca e acompanhamento de estágios para estudantes de Ciência da Computação. Projeto Integrador de Engenharia de Software (CEUB, 2026/2, Opção B · Projeto pessoal).

![CI](https://github.com/G-Adjuto/Trabalho_EngSof/actions/workflows/ci.yml/badge.svg)

## O que faz

- Cadastra e busca vagas de estágio por texto e filtros combinados (área, cidade, modalidade, bolsa mínima).
- Guarda vagas favoritas.
- Registra candidaturas e acompanha cada uma em um quadro por etapa: interessado, candidatado, entrevista, aprovado, reprovado.

## Como rodar

Requisitos: Python 3.10 ou superior.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app wsgi run
```

Abra http://127.0.0.1:5000. O banco SQLite é criado na primeira execução. Para usar outro arquivo, defina `ESTAGIOHUB_DB`.

## Testes

```bash
pytest --cov=app --cov-report=term-missing
```

O pipeline (GitHub Actions) roda os testes a cada push e pull request e exige cobertura mínima de 85%.

## API

| Método | Rota | Descrição |
|---|---|---|
| POST | `/api/vagas` | Cadastra vaga |
| GET | `/api/vagas` | Lista e filtra (`q`, `area`, `cidade`, `modalidade`, `remuneracao_min`) |
| GET | `/api/vagas/<id>` | Detalha vaga |
| POST, DELETE | `/api/favoritos/<vaga_id>` | Favorita e desfavorita |
| GET | `/api/favoritos` | Lista favoritas |
| POST | `/api/candidaturas` | Registra candidatura |
| PATCH | `/api/candidaturas/<id>` | Atualiza etapa e anotações |
| GET | `/api/candidaturas` | Lista (filtro `status`) |

## Documentação

Tudo está em [`docs/`](docs/README.md): processo em BPMN, requisitos e backlog, arquitetura, modelo de dados, UML, protótipo, ADRs, plano de gestão, jornada, roteiro de retomada e lições aprendidas.

## Estrutura

```
app/        código da aplicação
tests/      testes automatizados
docs/       documentação do projeto
scripts/    utilitários (issues, burndown)
```

## Licença e autoria

Projeto acadêmico. Autor: _preencha com seu nome_.
