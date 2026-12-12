# Ficha 3 · Matriz de rastreabilidade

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
| RN04 | — | ON DELETE CASCADE; DELETE `/api/vagas/<id>` | `excluir_vaga`, `db.py` | def004_excluir_vaga_remove_candidatura_e_favorito | — |

A matriz mostrou uma lacuna: RN04 existia no banco, mas sem rota nem teste (DEF-004); a rota DELETE e o teste foram adicionados. Cadeia completa: problema (U1), BPMN (U2), requisitos (U3), projeto (U4), código e testes (U5 e U6) e release (U7).
