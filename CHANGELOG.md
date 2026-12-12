# Changelog

Formato baseado em Keep a Changelog. Versionamento semântico.

## [1.0.0] - MVP

### Adicionado
- Cadastro, listagem, busca por texto e filtros de vagas (RF01 a RF03).
- Favoritos (RF04).
- Candidaturas com 5 etapas e anotações (RF05 a RF07).
- Página inicial com busca e quadro de candidaturas (RF08).
- Suíte de 23 testes automatizados e pipeline com cobertura mínima de 85%.
- Exclusão de vaga com cascata em favoritos e candidaturas (`DELETE /api/vagas/<id>`, RN04).
- Documentação completa em `docs/`.

### Corrigido
- DEF-001: título não textual derrubava o cadastro (500); agora retorna 400.
- DEF-002: remuneração NaN gerava erro 500; agora retorna 400.
- DEF-003: `vaga_id` booleano era aceito; agora retorna 400.
- DEF-004: RN04 sem rota que a exercitasse; rota DELETE implementada.

### Fora desta versão
- Contas de usuário, lembretes, importação de vagas e métricas (ver `docs/requisitos/backlog.csv`).

> Ao publicar a release no GitHub, use a tag `v1.0.0` e cole estas notas.
