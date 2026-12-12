# Plano Simplificado de Gerenciamento (A01 a A12) e Kanban

O projeto é gerenciado de forma híbrida: marcos, EAP e caminho crítico para o que é fixo, e backlog com Kanban para o que muda. A numeração A01 a A12 é a do Kit de Artefatos da Aula 10 (professor Uender Amaral); a estrutura segue as 7 seções do plano de projeto de Sommerville (23.2.1, p. 636) e o ciclo de vida em 5 áreas de foco do PMBOK 8 (PMI, 2025).

| Área de foco (PMBOK 8) | Artefatos |
| --- | --- |
| Iniciação | A01 Termo de Abertura, A02 Partes interessadas |
| Planejamento | A03 Escopo e EAP, A04 Cronograma e marcos, A05 Estimativas, A06 Matriz RACI, A07 Riscos, A08 Comunicação |
| Execução | Backlog e quadro Kanban em uso; reuniões e decisões registradas |
| Monitoramento e controle | A09 Status e indicadores, A10 Registro de mudanças |
| Encerramento | A11 Aceite e encerramento, A12 Lições aprendidas |

### A01 · Termo de Abertura do Projeto (TAP)

| Campo | Conteúdo |
| --- | --- |
| Projeto | EstagioHub, release 1.0.0 (Projeto Integrador, Ciclo 2, Opção B) |
| Justificativa | A busca de estágio é dispersa e o acompanhamento das candidaturas é informal; não há um lugar único com o estado de cada processo |
| Objetivo SMART | Publicar até a entrega final (13/12/2026, a confirmar) a release v1.0.0 com os 11 itens B01 a B11, suíte de testes verde no pipeline com cobertura ≥ 85%, plano A01 a A12 |
| Entregas | Sistema versionado, documentação em `docs/`, release v1.0.0, pacote de handover, Fichas 1 a 10 |
| Marcos | M1 Iteração 1 (jornada e planejamento), M2 Iteração 2 (construção e qualidade), M3 Iteração 3 (entrega e sustentação), M4 Entrega final |
| Premissas e restrições | Equipe de uma pessoa; Python, Flask e SQLite; GitHub gratuito; cerca de 2 sessões de trabalho de 3,5 h por dia; sem orçamento |
| Riscos iniciais | Prazo curto; escopo crescente |
| Patrocinador e GP | Patrocinador: prof. Uender Amaral. Gerente do projeto: o aluno Gabriel Siqueira |

### A02 · Registro de partes interessadas

| Parte | Papel | Interesse | Poder | Estratégia |
| --- | --- | --- | --- | --- |
| Aluno | Gerente, desenvolvedor e QA | Alto | Alto | Gerenciar de perto |
| Prof. Uender Amaral | Patrocinador e avaliador | Alto | Alto | Entregar por iteração; entrega final |
| Estudantes de Ciência da Computação | Usuários principais (hipótese de trabalho) | Alto | Baixo | Manter informados; validar com colegas **\[preencher\]** |
| Coordenação de estágios | Usuária secundária (cadastro de vagas) | Médio | Baixo | Informar |
| Colega revisor | Testa o roteiro de retomada | Baixo | Baixo | Monitorar |

### A03 · Escopo e EAP

**Dentro do escopo:** RF01 a RF08 e RNF01 a RNF04 (11 itens, 24 pontos), testes, pipeline, documentação e release. **Fora:** RF09 a RF12 (31 pontos) e RNF05.

| Código | Pacote de trabalho | Atividade (A04) | Entrega |
| --- | --- | --- | --- |
| 1 | **Gestão** |  |  |
| 1.1 | TAP e partes interessadas | B | A01, A02 |
| 1.2 | EAP, cronograma, RACI, riscos e comunicação | F | A03 a A08 |
| 1.3 | Status, mudanças, aceite e lições | J | A09 a A12 |
| 2 | **Processo e requisitos** |  |  |
| 2.1 | BPMN AS-IS e TO-BE | C | Diagrama BPMN |
| 2.2 | Requisitos, MoSCoW, histórias e backlog | D | Backlog priorizado |
| 3 | **Projeto do sistema** |  |  |
| 3.1 | Arquitetura e modelo de dados | E | Diagramas e ADRs |
| 3.2 | UML e protótipo | E | UML e wireframes |
| 4 | **Implementação** |  |  |
| 4.1 | Ambiente, repositório e Kanban | A | Repositório e quadro |
| 4.2 | MVP em branches e PRs | G | Código versionado |
| 5 | **Qualidade** |  |  |
| 5.1 | Testes automatizados e pipeline | H | Suíte verde, cobertura |
| 5.2 | Registro de defeitos | H | Issues bug |
| 6 | **Sustentação** |  |  |
| 6.1 | Release, README, ADRs e handover | I | v1.0.0 e roteiro de retomada |
| 6.2 | Fichas do Caderno | K | Fichas 1 a 10 |
| 6.3 | Revisão final e entrega | L | Repositório e checklist de entrega |

Regra dos 100%: a EAP contém todo o trabalho, e somente ele; o que não está na EAP não é escopo.

### A04 · Cronograma, marcos e caminho crítico

Unidade: sessão de trabalho (cerca de 3,5 h), com 2 sessões por dia. Tarefas pequenas por natureza: Sommerville (23.3, p. 639) recomenda tarefas de 1 semana a 2 meses, o que não cabe em um projeto de poucos dias; por isso as atividades são medidas em sessões.

| Atividade | Descrição | Depende de | Duração | Início | Término | Folga | Crítica |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | Ambiente, repositório e Kanban | — | 1 | 0 | 1 | 5 | Não |
| B | Problema, visão, TAP e partes interessadas | — | 1 | 0 | 1 | 0 | Sim |
| C | BPMN AS-IS e TO-BE | B | 1,5 | 1 | 2,5 | 0 | Sim |
| D | Requisitos, MoSCoW, histórias e backlog | C | 1,5 | 2,5 | 4 | 0 | Sim |
| E | Arquitetura, dados, UML e protótipo | D | 2 | 4 | 6 | 0 | Sim |
| F | EAP, cronograma, RACI, riscos e comunicação | B | 2 | 1 | 3 | 6 | Não |
| G | Implementação do MVP em branches e PRs | A, E | 2 | 6 | 8 | 0 | Sim |
| H | Testes, pipeline e defeitos | G | 1 | 8 | 9 | 0 | Sim |
| I | Release, README, ADRs e handover | H, E | 1 | 9 | 10 | 0 | Sim |
| J | Status, mudanças, aceite e lições | H, F | 1 | 9 | 10 | 0 | Sim |
| K | Fichas 1 a 10 | I, J | 2 | 10 | 12 | 0 | Sim |
| L | Revisão final e entrega | K | 1 | 12 | 13 | 0 | Sim |

Caminho crítico: B → C → D → E → G → H → (I e J, em paralelo e ambos críticos) → K → L, com 13 sessões. As atividades A (folga 5) e F (folga 6) têm folga.

Como há uma pessoa só, o trabalho em paralelo vira sequencial: o esforço total é de 17 sessões, ou 8,5 dias a 2 sessões por dia. Com a contingência de 30% a 50% recomendada por Sommerville (p. 640), o total sobe para 22 a 25,5 sessões (11 a 12,75 dias). Esse número não cabe na janela até a entrega e é o motivo do risco R01 e da regra de cortar escopo.

Marcos (marco é ponto de revisão; entregável é o produto, Sommerville p. 641): M1 08/12, M2 10/12, M3 12/12 e M4 entrega final 13/12, todas as datas **\[confirmar com o calendário da turma\]**.

### A05 · Estimativas (PERT e Planning Poker)

Estimativa de três pontos: E = (O + 4M + P) ÷ 6, em sessões. As faixas O e P refletem a incerteza da fase de requisitos no cone de Sommerville (Fig. 23.9, p. 647: de 0,5x a 2x).

| Atividade | Otimista | Mais provável | Pessimista | E | Adotado |
| --- | --- | --- | --- | --- | --- |
| A | 0,5 | 1 | 2 | 1,08 | 1 |
| B | 0,5 | 1 | 2 | 1,08 | 1 |
| C | 1 | 1,5 | 3 | 1,67 | 1,5 |
| D | 1 | 1,5 | 3 | 1,67 | 1,5 |
| E | 1 | 2 | 3 | 2,00 | 2 |
| F | 1 | 2 | 3 | 2,00 | 2 |
| G | 1 | 2 | 4 | 2,17 | 2 |
| H | 0,5 | 1 | 2 | 1,08 | 1 |
| I | 0,5 | 1 | 2 | 1,08 | 1 |
| J | 0,5 | 1 | 2 | 1,08 | 1 |
| K | 1 | 2 | 3 | 2,00 | 2 |
| L | 0,5 | 1 | 1,5 | 1,00 | 1 |

A soma dos E é 17,9 sessões; adotou-se 17 ao arredondar para 0,5. O pessimista distante do mais provável em G (4 contra 2) revela risco e está registrado em R01.

Planning Poker nos itens do backlog (escala 1, 2, 3, 5, 8, 13): como há um único estimador, foram feitas duas rodadas em momentos diferentes, discutindo as diferenças; o resultado está na coluna Pontos do backlog (24 pontos no MVP).

### A06 · Matriz RACI

Equipe de uma pessoa, então o RACI separa **papéis**, não pessoas. Pela fórmula n × (n − 1) de Sommerville (p. 627), n = 1 gera 0 vias de comunicação internas; a comunicação que importa é com o patrocinador.

| Atividade | Aluno como gerente | Aluno como desenvolvedor e QA | Aluno como cliente (aceite) | Prof. Uender |
| --- | --- | --- | --- | --- |
| TAP e partes interessadas (A01, A02) | R | C | I | A |
| EAP, cronograma, riscos e comunicação (A03 a A08) | A/R | C | I | I |
| Requisitos e priorização | A | C | R | I |
| Projeto do sistema | I | A/R | C | I |
| Implementação e testes | I | A/R | I | I |
| Mudanças (A10) | A/R | C | C | I |
| Aceite da release (A11) | C | R | A | I |
| Entrega final | A/R | R | C | C |

Legenda: R responsável, A aprovador, C consultado, I informado.

## Gerenciamento do Projeto Integrador: A07 a A12 e Kanban

### A07 · Registro de riscos

Processo: identificar, analisar, planejar e monitorar, de forma iterativa (Sommerville, 22.1, p. 610–613, Fig. 22.2). Tipos de risco: estimativa, organizacional, pessoas, requisitos, tecnologia e ferramentas (p. 613). Escalas de probabilidade e efeito: Fig. 22.4 (p. 614). Estratégias: evitar, minimizar e contingência (Fig. 22.5, p. 615). Indicadores: Fig. 22.6 (p. 616).

| Probabilidade \\ Efeito | Tolerável | Grave | Catastrófico |
| --- | --- | --- | --- |
| Alta |  | R01 |  |
| Moderada | R03 | R02, R06, R07 | R04 |
| Baixa | R08 |  | R05 |

| ID | Risco | Tipo | Prob. × Efeito | Estratégia e ação | Responsável | Indicador |
| --- | --- | --- | --- | --- | --- | --- |
| R01 | Prazo curto e estimativa otimista | Estimativa | Alta × Grave | Minimizar e contingência: reservar 30% a 50% (p. 640); cortar RF07 e RF08 (Should) se o burndown ficar acima do ideal (p. 645–646) | GP | Cronograma não cumprido; defeitos não resolvidos |
| R02 | Escopo cresce sem registro | Requisitos | Moderada × Grave | Evitar: toda mudança passa pelo A10 e por MoSCoW | GP | Muitas solicitações de mudança |
| R03 | Pipeline falha perto da entrega | Ferramentas | Moderada × Tolerável | Minimizar: rodar pytest localmente antes do push; PRs pequenos | Desenvolvedor | Queixas e falhas recorrentes do CI |
| R04 | Aluno único sobrecarregado ou indisponível | Pessoas | Moderada × Catastrófico | Minimizar: papéis no RACI e documentação. Contingência: priorizar A01, A03, A04 e A07 (Aula 10, slide 44) | GP | Atrasos sucessivos; poucos commits |
| R05 | Perda do código ou da documentação | Tecnologia | Baixa × Catastrófico | Evitar: push diário ao GitHub; documentos versionados em `docs/` | Desenvolvedor | Dias sem commit |
| R06 | Sistema não sobe em outra máquina | Tecnologia | Moderada × Grave | Contingência: roteiro de retomada testado por um colega; README completo | Desenvolvedor | Falha no teste de retomada |
| R07 | Fichas do Caderno incompletas | Organizacional | Moderada × Grave | Minimizar: preencher cada ficha ao fechar a etapa correspondente | GP | Fichas em branco |
| R08 | Atualização de dependência quebra a suíte | Ferramentas | Baixa × Tolerável | Evitar: versões mínimas em `requirements.txt`; monitorar no pipeline | Desenvolvedor | Teste que passava e passa a falhar |

### A08 · Plano de comunicação

| Quem | O quê | Quando | Canal | Responsável |
| --- | --- | --- | --- | --- |
| Prof. Uender Amaral | Entrega de cada iteração, dúvidas e entrega final | Datas da disciplina | Repositório GitHub | GP |
| Aluno (gerente e desenvolvedor) | Revisão do quadro e do burndown | A cada sessão de trabalho | GitHub Projects | GP |
| Colega revisor | Teste do roteiro de retomada | Antes da entrega | Mensagem e repositório | Desenvolvedor |

### A09 · Relatório de status e indicadores

Indicadores: burndown (pontos restantes), valor agregado e cobertura de testes. Revisar o progresso a cada ciclo de trabalho e anotar as discrepâncias (Sommerville, 23.2.2, p. 638); no projeto, a cada dia.

| Data | Ideal (pontos restantes) | Real (pontos restantes) |
| --- | --- | --- |
| 06/12 | 24 | **\[preencher\]** |
| 07/12 | 24 | **\[preencher\]** |
| 08/12 | 24 | **\[preencher\]** |
| 09/12 | 16 | **\[preencher\]** |
| 10/12 | 8 | **\[preencher\]** |
| 11/12 | 2 | **\[preencher\]** |
| 12/12 | 0 | **\[preencher\]** |

O gráfico é gerado por `python scripts/burndown.py` a partir de `docs/gestao/burndown.csv`. Uma linha real acima da ideal sinaliza atraso.

Valor agregado (Vargas, 2018): VP valor planejado, VA valor agregado, CR custo real, IDP = VA ÷ VP (prazo) e IDC = VA ÷ CR (custo). Custo medido em horas: orçamento total de 17 sessões × 3,5 h = 59,5 h, a 7 h por dia. Abaixo de 1 é ruim: IDP 0,80 é atraso e IDC 0,89 é gasto acima do que foi entregue (exemplo da Aula 10).

| Data | VP (h) | VA (h) | CR (h) | IDP | IDC |
| --- | --- | --- | --- | --- | --- |
| 08/12 | 21 | **\[preencher\]** | **\[preencher\]** |  |  |
| 10/12 | 35 | **\[preencher\]** | **\[preencher\]** |  |  |
| 12/12 | 49 | **\[preencher\]** | **\[preencher\]** |  |  |

Modelo de relatório de status: data; resumo em uma frase; marcos cumpridos; pontos restantes; IDP e IDC; riscos que mudaram; decisões e mudanças; próximos passos. Publicar em `docs/gestao/`.

### A10 · Registro de mudanças

Fluxo (Sommerville, 25.3, Fig. 25.14, p. 709–711): solicitação de mudança, verificar validade, análise de impacto e custo, decisão (CCB), modificar e testar, fechar e registrar. O CCB aqui é o próprio GP, com o professor como patrocinador informado.

| ID | Data | Solicitação | Impacto | Decisão | Situação |
| --- | --- | --- | --- | --- | --- |
| CRF-001 | 06/12 | Fixar o MVP e tirar RF09 a RF12 do escopo | −31 pontos; sem login nesta versão; ADR-003 prevê reavaliação | Aprovada | Fechada |
| CRF-002 | 08/12 | Alinhar o plano ao material da Aula 10: etapas U1 a U7, artefatos A01 a A12, abordagem híbrida e Kanban com WIP ≤ 2 | Reescrita da documentação de gestão; sem impacto no código | Aprovada | Fechada |

Novas mudanças: abrir issue com o rótulo `mudanca`, classificar por MoSCoW, registrar o impacto no prazo e decidir.

### A11 · Termo de aceite e encerramento

| Requisito | Critério de aceite | Evidência | Aceito |
| --- | --- | --- | --- |
| RF01 | Dados válidos criam a vaga; inválidos retornam 400 | Testes de RF01 passando | \[ \] |
| RF02 e RF03 | Busca e filtros combinados retornam só as vagas corretas | Testes e demonstração | \[ \] |
| RF04 | Favoritar é idempotente e a lista reflete os favoritos | Testes de RF04 | \[ \] |
| RF05 e RF06 | Candidatura nasce como interessado, é única por vaga e muda de etapa | Testes e demonstração | \[ \] |
| RF07 e RF08 | Anotações salvas; cada candidatura na coluna do seu status | Demonstração na página inicial | \[ \] |
| RNF01 | Sistema sobe seguindo o README | Roteiro executado do zero por um terceiro | \[ \] |
| RNF03 | Cobertura ≥ 85% | Pipeline da tag v1.0.0 | \[ \] |

Encerramento: release publicada, handover testado, lições registradas, retrospectiva feita e quadro finalizado. Um projeto sem encerramento formal não termina: apenas é abandonado (Aula 10, slide 37). Data do aceite e responsável: **\[preencher\]**.

### A12 · Lições aprendidas

O que repetir, o que evitar e o que mudar; a retrospectiva avalia o processo, não as pessoas. As três primeiras linhas já aconteceram no projeto; complete as demais com a sua experiência.

| Tipo | Lição | Evidência | Ação futura |
| --- | --- | --- | --- |
| Evitar | Planejar sem ler o material oficial: a primeira versão do plano usou nomes de etapas e artefatos supostos | CRF-002 | Ler a rubrica e os slides antes de planejar |
| Evitar | Confiar só na cobertura: 100% de cobertura e ainda 4 defeitos reais | DEF-001 a DEF-004 | Testar entradas inválidas, não só linhas executadas |
| Mudar | Estimar antes de montar o cronograma: o esforço (17 sessões) supera a janela até a entrega | A04 e A05 | Estimar com PERT no início e já definir o corte de escopo |
| Repetir | Registrar decisões em ADRs desde o início: cada escolha de arquitetura ficou justificada e rastreável | ADR-001 a ADR-004 | Escrever o ADR no mesmo PR da decisão |
| Mudar | Validar o tipo dos dados de entrada na API desde a primeira versão, em vez de só presença e formato | DEF-001 a DEF-003 | Incluir entradas inválidas na definição de pronto |

### Quadro Kanban

Ferramenta: GitHub Projects, ligado às issues, aos PRs e à release do repositório (Aula 10, slide 39: backlog ligado a issues, código, PR e release, abordagem ágil e DevOps); Trello é a alternativa equivalente. A escolha foi pelo vínculo direto com o repositório.

| Coluna | Regra |
| --- | --- |
| A FAZER | Pode ter várias tarefas |
| FAZENDO | No máximo 2 tarefas ao mesmo tempo (WIP ≤ 2) |
| EM REVISÃO | No máximo 2 tarefas (PR aberto; verificar antes do check-in) |
| FEITO | PR mesclado e CI verde |

Cartões a criar (um por item do backlog e um por defeito, cada um com sua issue): B01 a B11, DEF-001 a DEF-004, TAP/EAP, BPMN, backlog, UML e protótipo, burndown, release, Fichas. Atualizar o quadro ao fim de cada sessão; coluna cheia é gargalo visível. **\[preencher\]** link do quadro.

### As 10 peças do Plano Simplificado

| Peça | Onde está |
| --- | --- |
| 1 Objetivo e valor | A01 |
| 2 Partes interessadas | A02 |
| 3 Escopo e EAP | A03 |
| 4 Critérios de aceitação | Histórias (U3) e A11 |
| 5 Cronograma e marcos | A04 |
| 6 Responsáveis (RACI) | A06 |
| 7 Quadro Kanban em uso | Seção Quadro Kanban |
| 8 Riscos com estratégia | A07 |
| 9 Indicadores | A09 |
| 10 Ferramenta justificada | Seção Quadro Kanban e abordagem híbrida (U3) |


## Gráfico de burndown

![Burndown](burndown.png)

A linha real é preenchida em `burndown.csv` conforme as issues são fechadas; depois rode `python scripts/burndown.py` para atualizar a imagem.
