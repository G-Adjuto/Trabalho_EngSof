# Fichas do Caderno de Dinâmicas

O Caderno de Dinâmicas não foi enviado, então o formato exato das fichas é desconhecido. A rubrica liga as Fichas 1 e 3 à jornada, as 4, 8 e 10 à sustentação; as Fichas 5 e 6 se ligam à apresentação, que não se aplica neste trabalho. O conteúdo das demais está pronto abaixo para transcrever. As Fichas 2, 7 e 9 não aparecem na rubrica.

| Ficha | Tema (segundo a rubrica) | Situação |
| --- | --- | --- |
| 1 | Linha do tempo da jornada (critério 1) | Conteúdo pronto, abaixo |
| 3 | Matriz de rastreabilidade (critério 1) | Conteúdo pronto, abaixo |
| 4, 8 e 10 | Sustentação e encerramento (critério 7) | Conteúdo em U7, A11 e A12; a lição aprendida exige a sua experiência real |
| 5 e 6 | Apresentação e defesa (critério 8) | Não se aplicam (sem defesa) |
| 2, 7 e 9 | Não identificadas | Pendente: depende do Caderno |

### Ficha 1 · Linha do tempo da jornada

Cada etapa deixa uma evidência ligada à seguinte. A coluna de data real é a prova de que a jornada foi percorrida; preencha conforme concluir.

| Etapa | Nome (Ciclo 1) | Ferramentas | Artefato | Evidência | Data planejada | Data real | Liga com |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U1 | Visão geral: problema e qualidade | — | Problema, visão, atributos de qualidade | `docs/requisitos/problema-e-visao.md` | 06/12 | 11/12 (PR #31) | U2 |
| U2 | Processos | Editor BPMN 2.0 | BPMN AS-IS e TO-BE | `docs/processo/` | 07/12 | 11/12 (PR #31) | U3 |
| U3 | Requisitos | Miro, Trello | Requisitos, MoSCoW, histórias, backlog | `docs/requisitos/` | 07/12 | 11/12 (PR #31) | U4 |
| U4 | Projeto | Arquitetura, UML | Arquitetura, dados, UML, protótipo, ADRs | `docs/projeto/`, `docs/adrs/` | 08/12 | 11/12 (PR #32) | U5 |
| U5 | Implementação | Ambiente, Git e GitHub | Repositório, branches, PRs, MVP | Histórico do GitHub | 09/12 | 11/12 (PR #33) | U6 |
| U6 | Testes | pytest, GitHub Actions | Suíte, pipeline, issues de defeito | `tests/`, `ci.yml` | 10/12 | 11/12 (PRs #34, #36 e #37) | U7 |
| U7 | Sustentação | Release, ADR | Release, README, roteiro de retomada | Tag `v1.0.0`, `docs/entrega/` | 11/12 | **\[preencher\]** | Gerenciamento |

O Ciclo 2 (gerenciar e entregar) corre em paralelo: A01 a A12 de 06/12 a 12/12, três iterações e a entrega final.

### Ficha 3 · Matriz de rastreabilidade

| Requisito | História | Projeto | Código | Teste | Backlog |
| --- | --- | --- | --- | --- | --- |
| RF01 | HU01 | Tabela `vagas`; POST `/api/vagas` | `criar_vaga` | criar\_vaga\_valida, sem\_campos\_obrigatorios, modalidade\_invalida, remuneracao\_invalida | B01 |
| RF02 | HU02 | GET `/api/vagas?q=` | `listar_vagas` | listar\_sem\_filtros, busca\_por\_texto, detalhar\_vaga | B02 |
| RF03 | HU03 | GET `/api/vagas` com filtros | `listar_vagas` | filtros\_area\_cidade\_modalidade\_remuneracao | B03 |
| RF04 | HU04 | Tabela `favoritos`; `/api/favoritos` | `favoritar`, `desfavoritar`, `listar_favoritos` | favoritar\_e\_listar, favoritar\_vaga\_inexistente, desfavoritar | B06 |
| RF05 | HU05 | Tabela `candidaturas`; POST | `criar_candidatura` | criar\_candidatura\_status\_padrao, criar\_candidatura\_validacoes | B04 |
| RF06 | HU06 | PATCH; diagrama de estados | `atualizar_candidatura` | atualizar\_status\_e\_anotacoes, atualizar\_candidatura\_erros | B05 |
| RF07 | HU06 | Campo `anotacoes` | `atualizar_candidatura` | atualizar\_status\_e\_anotacoes | B07 |
| RF08 | HU06 | Tela 2; GET `/api/candidaturas` | `listar_candidaturas`, `index.html` | listar\_candidaturas\_com\_filtro, home\_e\_saude | B08 |
| RNF01 | — | README | `wsgi.py` | home\_e\_saude | B10 |
| RNF03 | — | ADR-004 | `ci.yml` | Pipeline | B09 |
| RN04 | — | ON DELETE CASCADE | `db.py` | Sem teste (DEF-004) | — |

A matriz mostra uma lacuna: RN04 existe no banco, mas não há rota nem teste que a exercite (DEF-004). Cadeia completa: problema (U1), BPMN (U2), requisitos (U3), projeto (U4), código e testes (U5 e U6) e release (U7).
