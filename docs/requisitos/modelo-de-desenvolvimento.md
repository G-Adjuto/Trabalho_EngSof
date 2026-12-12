# Modelo de desenvolvimento adotado

## Decisão

**Scrum adaptado a trabalho individual, com quadro Kanban e limite de trabalho em andamento (WIP = 2).** Três iterações curtas alinhadas às iterações da disciplina:

| Iteração | Foco | Saída |
|---|---|---|
| 1 · Jornada e planejamento | Problema, processo, requisitos, projeto, TAP, EAP, cronograma e riscos | Documentos em `docs/` |
| 2 · Construção e qualidade | MVP, repositório, testes, pipeline, Kanban em uso | Código e CI verde |
| 3 · Entrega e sustentação | Release, README, ADRs, roteiro de retomada, lições aprendidas | Tag `v1.0.0` |

## Justificativa

- **Escopo pequeno e prazo fixo:** requisitos conhecidos e estáveis para o MVP, mas com prioridades que podem mudar, o que favorece um ciclo iterativo com backlog priorizado (Sommerville, *Engenharia de Software*, 10. ed., 2018, sobre desenvolvimento incremental).
- **Uma pessoa só:** cerimônias do Scrum completas (planejamento, daily, revisão, retrospectiva) não fazem sentido para um time de um. Foram mantidos os artefatos e eventos de valor: backlog do produto, meta da iteração, incremento e retrospectiva (*The Scrum Guide*, Schwaber e Sutherland, 2020).
- **Kanban para fluxo e WIP:** o quadro com limite de trabalho em andamento evita abrir várias frentes ao mesmo tempo (Anderson, *Kanban*, 2010).
- **Descartado:** cascata pura, porque não permitiria ajustar prioridades com o que se aprende ao construir (Pressman e Maxim, 9. ed., 2021, sobre modelos prescritivos e seus limites).

## Quadro Kanban

Colunas: Backlog → Pronto para fazer → Em andamento (WIP 2) → Em revisão (PR) → Concluído. Cada card é uma história ou item de `backlog.csv` e referencia sua issue no GitHub.
