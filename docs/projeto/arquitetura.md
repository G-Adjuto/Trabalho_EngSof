# Arquitetura do sistema (Etapa U3)

## Visão geral

Aplicação web monolítica em camadas, com API REST em JSON e uma página HTML simples que consome essa API.

```mermaid
flowchart TB
    subgraph Cliente
        N[Navegador: index.html + JavaScript]
    end
    subgraph Servidor["Servidor Flask"]
        R[Camada de rotas: app/routes.py]
        D[Camada de dados: app/db.py]
    end
    B[(SQLite: estagiohub.sqlite3)]
    N -- HTTP/JSON --> R
    R --> D
    D --> B
```

![Arquitetura em camadas](img/arquitetura.png)

## Decisões e justificativas

| Decisão | Justificativa | Registro |
|---|---|---|
| Monólito em camadas | Escopo pequeno e uma pessoa desenvolvendo; microsserviços adicionariam custo sem benefício (Fowler, *Patterns of Enterprise Application Architecture*, 2002; Fowler, "MonolithFirst", 2015) | ADR-001 |
| Flask | Leve e adequado para API pequena, e a linguagem Python é a usada em sala (Grinberg, *Flask Web Development*, 2018) | ADR-002 |
| SQLite | Sem servidor, sem configuração, reproduzível por terceiros; suficiente para o volume do MVP | ADR-003 |
| Fábrica de aplicação (`create_app`) | Permite banco isolado por teste e configuração por ambiente | ADR-002 |
| Pipeline com GitHub Actions e cobertura mínima | Integração contínua dá feedback a cada push (Humble e Farley, *Continuous Delivery*, 2010) | ADR-004 |

## Endpoints

| Método | Rota | Requisito |
|---|---|---|
| POST | `/api/vagas` | RF01 |
| GET | `/api/vagas` (`q`, `area`, `cidade`, `modalidade`, `remuneracao_min`) | RF02, RF03 |
| GET | `/api/vagas/<id>` | RF02 |
| DELETE | `/api/vagas/<id>` | RN04 |
| POST, DELETE | `/api/favoritos/<vaga_id>` | RF04 |
| GET | `/api/favoritos` | RF04 |
| POST | `/api/candidaturas` | RF05 |
| PATCH | `/api/candidaturas/<id>` | RF06, RF07 |
| GET | `/api/candidaturas` (`status`) | RF08 |
| GET | `/saude`, `/` | RNF01 |

## Riscos técnicos e limitações conhecidas

- Sem autenticação: qualquer pessoa com acesso à aplicação vê e altera os dados. Aceito para o MVP e registrado no backlog (RF09).
- SQLite não suporta bem muita escrita concorrente. Para múltiplos usuários, migrar para PostgreSQL (consequência registrada na ADR-003).
