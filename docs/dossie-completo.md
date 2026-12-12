# EstagioHub · Dossiê do Projeto Integrador

## Como usar este dossiê

Este dossiê reúne, em um só lugar, tudo o que o professor Uender Amaral pede no Projeto Integrador (Ciclo 2, 2026/2, Opção B, individual): a jornada U1 a U7, os artefatos A01 a A12, o quadro Kanbane as Fichas. Cada seção aponta a pasta do repositório onde a evidência deve ficar.

| Critério | Pontos | Onde está neste dossiê | Evidência no repositório |
| --- | --- | --- | --- |
| 1 · Jornada evidenciada | 6 | Fichas 1 e 3 | `docs/jornada/` |
| 2 · Processo e requisitos | 6 | U2 e U3 | `docs/processo/`, `docs/requisitos/` |
| 3 · Projeto do sistema | 4 | U4 | `docs/projeto/`, `docs/adrs/` |
| 4 · Ambiente, implementação e versionamento | 6 | U5 | commits, branches e PRs no GitHub |
| 5 · Qualidade e testes | 4 | U6 | `tests/`, GitHub Actions, issues com rótulo bug |
| 6 · Gerenciamento do Projeto Integrador | 8 | A01 a A12 e Kanban | `docs/gestao/`, quadro Kanban |
| 7 · Sustentação e encerramento | 2 | U7, A11 e A12 | release, README, `docs/entrega/` |
| 8 · Apresentação e defesa | 4 | Não aplicável neste trabalho (sem defesa) | — |

A nota de cada critério vai de 0 a 10 e vira pontos por (nota ÷ 10) × pontos máximos; o total é de 40 pontos.

O que este dossiê não pode inventar e fica com você: seu nome, as datas reais de cada etapa, os links do GitHub e do quadro, o histórico real de commits e PRs e as lições aprendidas. Esses campos aparecem marcados com **[preencher]**.

## U1 · Visão geral: problema e qualidade

O EstagioHub resolve a busca dispersa e o acompanhamento informal de estágios para estudantes de Ciência da Computação, reunindo vagas, filtros e um quadro de candidaturas em um só sistema.

**Problema.** Estudantes procuram estágio em vários canais ao mesmo tempo (sites de vagas, LinkedIn, grupos, murais, indicações). Isso gera três dores: a busca é dispersa e sem filtros padronizados; o acompanhamento fica em planilhas ou na memória; e o estudante não enxerga o funil (quantas candidaturas, em que etapa).

| Persona | Contexto | Necessidade |
| --- | --- | --- |
| Estudante de Ciência da Computação (principal) | 3º ao 7º semestre, busca primeiro estágio ou troca de estágio | Achar vagas aderentes e acompanhar cada candidatura em um só lugar |
| Coordenação de estágios (secundária) | Recebe vagas de empresas parceiras | Cadastrar vagas de forma padronizada |

As personas são hipóteses de trabalho; não houve pesquisa formal com usuários.

**Visão.** Para estudantes de Ciência da Computação que procuram estágio, o EstagioHub é um sistema web que reúne vagas, permite buscar com filtros relevantes e acompanhar cada candidatura por etapa. Diferente de planilhas e listas genéricas, liga a busca ao acompanhamento.

**Objetivos mensuráveis do MVP**

- Encontrar uma vaga combinando até 3 filtros em menos de 1 minuto.
- Registrar candidaturas e movê-las entre 5 etapas (interessado, candidatado, entrevista, aprovado, reprovado).
- Manter cobertura de testes de pelo menos 85%, medida no pipeline.

**Fora do escopo desta versão:** contas de usuário, importação automática de vagas, lembretes por e-mail e métricas do funil (ficam no backlog como Could ou Won't).

**Qualidade.** Sommerville (cap. 24, Fig. 24.2, p. 667) lista atributos de qualidade; foram priorizados cinco, cada um com uma forma de verificação.

| Atributo | Por que importa aqui | Como será verificado |
| --- | --- | --- |
| Usabilidade | O estudante precisa filtrar e acompanhar sem treino | Tarefa de busca em menos de 1 minuto (teste manual) |
| Testabilidade | A suíte automatizada sustenta a qualidade | Cobertura ≥ 85% no pipeline |
| Entendibilidade | Outra pessoa deve assumir o sistema | README, ADRs e roteiro de retomada |
| Modularidade | Rotas e dados separados facilitam a evolução | Camadas `routes` e `db` independentes |
| Portabilidade | Ambiente reproduzível por terceiros | SQLite sem servidor; `requirements.txt` |

**Opção escolhida:** B, projeto pessoal, individual. O OS\_OFB\_CEUB serve como referência de profundidade, não como entrega (apresentação do professor, slide 6).

## U2 · Processos: BPMN do processo de negócio

O processo modelado é a busca e o acompanhamento de um estágio; o diagrama TO-BE em BPMN 2.0 mostra como o EstagioHub substitui o acompanhamento informal. A notação é a BPMN 2.0 (OMG, 2011), padrão para processos de negócio, e a ferramenta de referência do curso é o Bizagi.

**AS-IS: como o estudante busca estágio hoje**

1. Decide buscar estágio.
2. Procura em vários sites e grupos.
3. Compara vagas de memória ou em notas soltas.
4. Gateway: a vaga é interessante? Se não, volta ao passo 2.
5. Candidata-se no canal da empresa.
6. Anota em planilha ou esquece.
7. Gateway: lembra de acompanhar? Se não, perde prazo ou retorno; se sim, atualiza a planilha à mão.

Problemas: busca dispersa, sem filtros, acompanhamento manual e sujeito a esquecimento.

**TO-BE: com o EstagioHub** (arquivos `docs/processo/processo-to-be.bpmn`, `.png` e `.pdf`, com raias Estudante, EstagioHub e Empresa)

| ID | Elemento BPMN | Nome | Raia |
| --- | --- | --- | --- |
| Início | Evento de início | Decide buscar estágio | Estudante |
| T1 | Tarefa | Buscar vagas e aplicar filtros | Estudante |
| S1 | Tarefa | Listar vagas filtradas | EstagioHub |
| G1 | Gateway exclusivo | Vaga interessante? Não volta a T1; sim segue | Estudante |
| T3 | Tarefa | Registrar candidatura (interessado) | Estudante |
| S2 | Tarefa | Salvar candidatura com status | EstagioHub |
| T4 | Tarefa | Candidatar-se no canal da empresa | Estudante |
| C1 | Tarefa | Conduzir processo seletivo | Empresa |
| T5 | Tarefa | Atualizar etapa e anotações | Estudante |
| S3 | Tarefa | Atualizar quadro de candidaturas | EstagioHub |
| G2 | Gateway exclusivo | Processo encerrado? Não volta a T5; sim segue | Estudante |
| Fim | Evento de fim | Resultado registrado (aprovado ou reprovado) | Estudante |

Os diagramas AS-IS e TO-BE têm raias e estão exportados em PNG e PDF.

**Justificativa do modelo.** BPMN foi escolhida por ser a notação do curso, legível por quem não programa e suficiente para mostrar decisões (gateways) e laços de repetição. O TO-BE separa o que o estudante faz do que o sistema registra, o que alimenta os requisitos RF02, RF03, RF05, RF06 e RF08.

| Problema no AS-IS | Solução no TO-BE | Requisito |
| --- | --- | --- |
| Busca dispersa e sem filtros | Busca única com filtros combinados | RF02, RF03 |
| Candidaturas esquecidas | Registro com status | RF05, RF06 |
| Sem visão do funil | Quadro por etapa | RF08 |

**Entregues:** `processo-as-is` e `processo-to-be` em `.bpmn`, `.png`, `.pdf` e `.svg`, em `docs/processo/`.

## U3 · Requisitos: MoSCoW, histórias e backlog

Os requisitos foram priorizados por MoSCoW e viraram um backlog de 15 itens, dos quais 11 (24 pontos) formam o MVP; o desenvolvimento segue um modelo híbrido, com marcos planejados, quadro Kanban e releases.

**Requisitos funcionais**

| ID | Requisito | MoSCoW |
| --- | --- | --- |
| RF01 | Cadastrar vaga (título, empresa, área, modalidade, cidade, bolsa, descrição) | Must |
| RF02 | Listar vagas e buscar por texto livre | Must |
| RF03 | Filtrar por área, cidade, modalidade e bolsa mínima, combinando filtros | Must |
| RF04 | Favoritar e desfavoritar vagas e listar as favoritas | Should |
| RF05 | Registrar candidatura em uma vaga (uma por vaga) | Must |
| RF06 | Mover a candidatura entre 5 etapas | Must |
| RF07 | Registrar anotações na candidatura | Should |
| RF08 | Ver as candidaturas em quadro por etapa | Should |
| RF09 | Autenticação e contas de usuário | Could |
| RF10 | Lembretes de prazo por e-mail | Could |
| RF11 | Importar vagas de sites externos | Won't (nesta versão) |
| RF12 | Painel de métricas do funil | Won't (nesta versão) |

**Requisitos não funcionais**

| ID | Requisito | MoSCoW | Verificação |
| --- | --- | --- | --- |
| RNF01 | Rodar localmente com poucos comandos | Must | README e roteiro de retomada |
| RNF02 | API em JSON com códigos HTTP corretos (400, 404, 409) | Must | Testes automatizados |
| RNF03 | Cobertura de testes ≥ 85% | Must | Pipeline |
| RNF04 | Persistência em SQLite sem servidor | Must | Camada `db` |
| RNF05 | Interface usável em tela de celular | Could | Layout fluido |

Regras de negócio: RN01, modalidade só aceita presencial, híbrido ou remoto; RN02, bolsa não pode ser negativa; RN03, no máximo uma candidatura por vaga; RN04, apagar uma vaga remove seus favoritos e candidaturas.

**Histórias de usuário e critérios de aceitação** (formato de Cohn: Como \[persona\], quero \[ação\] para \[benefício\])

| História | Critérios de aceitação (Dado, Quando, Então) |
| --- | --- |
| HU01 · Como coordenador, quero cadastrar uma vaga para que estudantes a encontrem (RF01) | Dados válidos criam a vaga com identificador; campo obrigatório vazio, modalidade inválida ou bolsa negativa retornam erro 400 |
| HU02 · Como estudante, quero buscar por palavra-chave para achar vagas sobre uma tecnologia (RF02) | A busca retorna só vagas com o termo no título, na empresa ou na descrição; sem filtro, lista todas da mais recente para a mais antiga |
| HU03 · Como estudante, quero combinar filtros para ver só vagas aderentes (RF03) | Filtros combinados aplicam todos os critérios; área e cidade ignoram maiúsculas; bolsa mínima não numérica retorna 400 |
| HU04 · Como estudante, quero favoritar vagas para revisitar depois (RF04) | Favoritar duas vezes mantém um favorito; vaga inexistente retorna 404; desfavoritar remove da lista |
| HU05 · Como estudante, quero registrar que me candidatei para não perder o controle (RF05) | A candidatura nasce como interessado; segunda candidatura na mesma vaga retorna 409; vaga inexistente retorna 404 |
| HU06 · Como estudante, quero mover a candidatura e anotar detalhes para saber onde estou (RF06, RF07, RF08) | Mudar status salva e atualiza a data; status fora das 5 etapas retorna 400; cada candidatura aparece na coluna do seu status |

Definição de pronto: código em branch com pull request, testes passando no pipeline, critérios de aceitação verificados e card movido para Feito no Kanban.

**Backlog priorizado** (pontos em escala de Planning Poker: 1, 2, 3, 5, 8, 13)

| ID | Item | Requisito | MoSCoW | Pontos | Iteração |
| --- | --- | --- | --- | --- | --- |
| B01 | Cadastrar vaga com validações | RF01 | Must | 3 | 2 |
| B02 | Listar vagas e busca por texto | RF02 | Must | 3 | 2 |
| B03 | Filtros combinados | RF03 | Must | 3 | 2 |
| B04 | Registrar candidatura | RF05 | Must | 2 | 2 |
| B05 | Mover candidatura entre etapas | RF06 | Must | 2 | 2 |
| B06 | Favoritar e desfavoritar | RF04 | Should | 2 | 2 |
| B07 | Anotações na candidatura | RF07 | Should | 1 | 2 |
| B08 | Quadro de candidaturas na página inicial | RF08 | Should | 3 | 2 |
| B09 | Pipeline de testes com cobertura mínima | RNF03 | Must | 2 | 2 |
| B10 | README e execução local | RNF01 | Must | 1 | 3 |
| B11 | Release v1.0.0 e documentação de retomada | — | Must | 2 | 3 |
| B12 | Contas de usuário e login | RF09 | Could | 8 | Backlog |
| B13 | Lembretes de prazo por e-mail | RF10 | Could | 5 | Backlog |
| B14 | Importação automática de vagas | RF11 | Won't | 13 | Backlog |
| B15 | Painel de métricas do funil | RF12 | Won't | 5 | Backlog |

Os 11 itens do MVP somam 24 pontos; os itens B12 a B15 (31 pontos) ficam fora do escopo.

**Mapa de requisitos (Miro ou similar).** Monte um quadro com o nó central EstagioHub e cinco ramos: Vagas (RF01 a RF03), Favoritos (RF04), Candidaturas (RF05 a RF08), Qualidade (RNF01 a RNF05) e Futuro (RF09 a RF12). Cores por MoSCoW: Must vermelho, Should amarelo, Could verde, Won't cinza. Exporte em PNG para `docs/requisitos/`. **\[preencher\]** link do quadro.

**Modelo de desenvolvimento: híbrido.**

| Parte | O que o projeto usa | Base |
| --- | --- | --- |
| Dirigida por plano | Marcos fixos (Iteração 1, 2, 3 e Entrega final), EAP, cronograma, caminho crítico e linha de base | Sommerville, 23.2, p. 635–636 |
| Ágil | Backlog priorizado, Planning Poker, Kanban com limite de trabalho em andamento e releases | Sommerville, 23.4, p. 644–646; Schwaber e Sutherland (2020) |
| Regra de ajuste | O prazo de entrega nunca é estendido; se necessário, o escopo é reduzido | Sommerville, 23.4, p. 645–646 |

Justificativa: o prazo e os critérios de avaliação são fixos (plano), mas a prioridade do conteúdo evolui (ágil). Sommerville defende uma mistura sensata de plano e agilidade, e aponta que o planejamento ágil funciona melhor com times pequenos e estáveis, o caso de um projeto individual. Pressman e Maxim (2021) descrevem os mesmos modelos de processo e seus limites. PMBOK 8 (PMI, 2025) trata a escolha da abordagem como adaptação ao contexto.

## U4 · Projeto do sistema: arquitetura, dados, UML e protótipo

O EstagioHub é um monólito em camadas (navegador, rotas Flask, camada de dados, SQLite), com modelo de dados de três tabelas e quatro decisões registradas em ADRs. Os diagramas em Mermaid estão em `docs/projeto/` e o BPMN em `docs/processo/`.

**Arquitetura**

| Camada | Arquivo | Responsabilidade |
| --- | --- | --- |
| Interface | `app/templates/index.html` | Busca, filtros e quadro de candidaturas, consumindo a API por JavaScript |
| Rotas (API REST) | `app/routes.py` | Validação, regras de negócio e respostas JSON com códigos HTTP |
| Dados | `app/db.py` | Conexão SQLite, esquema e restrições |
| Banco | `estagiohub.sqlite3` | Persistência (arquivo local, fora do Git) |
| Fábrica | `app/__init__.py` | `create_app(config)`: banco isolado por teste e configuração por ambiente |

Fluxo: o navegador chama a API em JSON; as rotas validam e usam a camada de dados; a camada de dados lê e grava no SQLite.

| Método | Rota | Requisito |
| --- | --- | --- |
| POST | `/api/vagas` | RF01 |
| GET | `/api/vagas` (`q`, `area`, `cidade`, `modalidade`, `remuneracao_min`) | RF02, RF03 |
| GET | `/api/vagas/<id>` | RF02 |
| POST, DELETE | `/api/favoritos/<vaga_id>` | RF04 |
| GET | `/api/favoritos` | RF04 |
| POST | `/api/candidaturas` | RF05 |
| PATCH | `/api/candidaturas/<id>` | RF06, RF07 |
| GET | `/api/candidaturas` (`status`) | RF08 |
| GET | `/saude`, `/` | RNF01 |

**Modelo de dados**

| Tabela | Campos | Restrições |
| --- | --- | --- |
| `vagas` | id, titulo, empresa, area, modalidade, cidade, remuneracao, descricao, criada\_em | `modalidade` com CHECK (presencial, hibrido, remoto) |
| `favoritos` | vaga\_id (PK, FK) | Chave estrangeira com ON DELETE CASCADE |
| `candidaturas` | id, vaga\_id (FK, UNIQUE), status, anotacoes, atualizada\_em | `status` com CHECK (5 etapas); UNIQUE garante uma candidatura por vaga |

Relacionamentos: uma vaga tem zero ou um favorito e zero ou uma candidatura. A validação existe em duas camadas, na API e no banco.

**UML**

| Diagrama | Conteúdo |
| --- | --- |
| Casos de uso | Estudante: buscar e filtrar vagas, favoritar vaga, registrar candidatura, atualizar etapa e anotações. Coordenador de estágios: cadastrar vaga |
| Classes | Vaga, Candidatura e Favorito, com as enumerações Modalidade (3 valores) e Status (5 valores); Vaga se associa a 0..1 Candidatura e 0..1 Favorito |
| Sequência: registrar candidatura e mudar de etapa | 1. Estudante clica em Acompanhar candidatura. 2. A página envia POST `/api/candidaturas`. 3. A API verifica se a vaga existe e se já há candidatura. 4. Grava com status interessado e devolve 201. 5. Estudante escolhe a etapa; a página envia PATCH. 6. A API atualiza status e data e devolve 200. 7. O card muda de coluna |
| Estados da candidatura | interessado, candidatado, entrevista, aprovado ou reprovado; a API aceita qualquer transição para o estudante poder corrigir um registro errado |

Os códigos Mermaid dos quatro diagramas estão em `docs/projeto/uml.md` (o GitHub os renderiza). Para o critério de ferramenta, reproduza-os no Miro ou similar e exporte PNG. **\[preencher\]** link do quadro.

**Protótipo de interface** (`docs/projeto/prototipo.html`, wireframes de média fidelidade)

| Tela | Conteúdo | Requisitos |
| --- | --- | --- |
| 1 · Busca de vagas | Campo de texto, filtros de área, cidade, modalidade e bolsa mínima, cartões de vaga com Favoritar e Acompanhar candidatura | RF02, RF03, RF04, RF05 |
| 2 · Quadro de candidaturas | Cinco colunas por etapa, seletor de etapa e anotações em cada card | RF05, RF06, RF07, RF08 |
| 3 · Cadastro de vaga | Formulário com campos obrigatórios marcados e erros de validação abaixo do campo | RF01 |

**Decisões de arquitetura (ADRs em `docs/adrs/`)**

| ADR | Decisão | Alternativa descartada | Consequência |
| --- | --- | --- | --- |
| 001 | Monólito em camadas | Microsserviços | Implantação e testes simples; extrair módulos só se o produto crescer (Fowler, MonolithFirst, 2015) |
| 002 | Flask com `create_app` | Django, FastAPI | Teste com banco isolado; SQL escrito à mão |
| 003 | SQLite | PostgreSQL | Zero configuração; limitação de escrita concorrente, reavaliar com contas de usuário (RF09) |
| 004 | CI com cobertura mínima de 85% | Rodar testes só localmente | Feedback a cada push (Humble e Farley, 2010) |

Coerência com os requisitos: cada endpoint, tabela e tela cita o requisito que atende; a matriz de rastreabilidade (Ficha 3) fecha o ciclo até o teste.

## U5 · Implementação: ambiente, Git e GitHub

O ambiente sobe do zero em poucos comandos e o versionamento segue o GitHub Flow, com uma branch e um pull request por item do backlog.

| Item | Escolha | Observação |
| --- | --- | --- |
| Editor | VS Code | Ferramenta de referência do curso |
| Linguagem | Python 3.10 ou superior |  |
| Framework e banco | Flask 3 (API REST) e SQLite | ADR-002 e ADR-003 |
| Dependências | `requirements.txt` (Flask, pytest, pytest-cov) | Versões mínimas fixadas |
| Configuração | Variável `ESTAGIOHUB_DB` troca o arquivo do banco | Padrão: `estagiohub.sqlite3` |

Reproduzir do zero:

```bash
git clone <url-do-repositorio>
cd estagiohub
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest && flask --app wsgi run
```

**Práticas de versionamento**

| Prática | Regra |
| --- | --- |
| Branch principal | `main` sempre verde; sem commit direto |
| Branches | `feature/B01-cadastro-vagas`, `fix/DEF-001-titulo-numerico`, `docs/...` |
| Commits | Pequenos, com mensagem no padrão Conventional Commits (`feat:`, `fix:`, `test:`, `docs:`, `chore:`) |
| Pull requests | Um por item do backlog, com `Closes #n`, checklist de pronto e CI verde antes do merge |
| Revisão | A coluna Em revisão do Kanban equivale a verificar antes do check-in (Sommerville, 24.4, p. 678) |
| Lançamentos | Tag `v1.0.0` e GitHub Release |

**Configuração de software segundo Sommerville (cap. 25)**

| Termo | Significado (p. 696–697) | No EstagioHub |
| --- | --- | --- |
| Codeline | Sequência de versões de um componente | Histórico de cada branch |
| Baseline | Conjunto de versões que compõem o sistema | Commit marcado com tag |
| Mainline | Sequência de baselines | A branch `main` |
| Branch e merge | Nova codeline e fusão de versões | Feature branches e pull requests |
| Construção | Integração contínua (Fig. 25.12, p. 706) | GitHub Actions |
| Mudanças | Fluxo de solicitação de mudança (Fig. 25.14, p. 709–711) | Issues e registro A10 |
| Lançamentos | Executável, configuração, dados e documentação (25.4, p. 714–715) | Release v1.0.0 |

**Plano de branches e pull requests** (um por item do backlog, nesta ordem)

| Branch | Item | Commit sugerido |
| --- | --- | --- |
| `chore/ambiente-e-ci` | B09 | `chore: estrutura do projeto, requirements e pipeline de testes` |
| `feature/B01-cadastro-vagas` | B01 | `feat: cadastra vaga com validações` |
| `feature/B02-listagem-e-busca` | B02 | `feat: lista vagas e busca por texto` |
| `feature/B03-filtros` | B03 | `feat: filtros combinados de vagas` |
| `feature/B04-candidatura` | B04 | `feat: registra candidatura` |
| `feature/B05-etapas` | B05 | `feat: move candidatura entre etapas` |
| `feature/B07-anotacoes` | B07 | `feat: anotações na candidatura` |
| `feature/B06-favoritos` | B06 | `feat: favoritar e desfavoritar vagas` |
| `feature/B08-quadro` | B08 | `feat: página inicial com quadro de candidaturas` |
| `docs/B10-readme` | B10 | `docs: README e roteiro de execução` |
| `release/B11-v1.0.0` | B11 | `docs: changelog e notas da release v1.0.0` |

Na entrega, os itens foram agrupados em oito pull requests mesclados (#31 a #38), todos no repositório: documentação de processo e requisitos, projeto e ADRs, MVP (B01 a B08), testes e pipeline (B09), correção do pipeline (DEF-005), correção dos defeitos DEF-001 a DEF-004, e gestão e entrega (B10).

Evidências do critério 4: link do repositório, histórico de commits, lista de PRs mesclados e um terceiro rodando o README sem ajuda. Repositório: https://github.com/G-Adjuto/Trabalho_EngSof

## U6 · Testes: pytest e GitHub Actions

A suíte tem 23 testes automatizados e 100% de cobertura (189 instruções), verificados em 11/12/2026; o pipeline exige 85%. A revisão de qualidade encontrou quatro defeitos reais (DEF-001 a DEF-004) e a primeira execução do pipeline revelou o DEF-005. Todos foram corrigidos por PR, com testes de regressão em `tests/test_regressao_defeitos.py`, e estão registrados como issues com o rótulo `bug`.

| Elemento | Escolha |
| --- | --- |
| Testes | pytest com o test client do Flask; banco SQLite temporário por teste |
| Cobertura | pytest-cov com `--cov-fail-under=85` |
| Pipeline | GitHub Actions (`.github/workflows/ci.yml`) em push na `main` e em todo pull request; Python 3.12 |
| Defeitos | Issues do GitHub com rótulo `bug` |

**Testes por requisito**

| Requisito | Testes | Qtde |
| --- | --- | --- |
| RF01 | criar\_vaga\_valida, sem\_campos\_obrigatorios, modalidade\_invalida, remuneracao\_invalida | 4 |
| RF02 | detalhar\_vaga, listar\_sem\_filtros, busca\_por\_texto | 3 |
| RF03 | filtros\_area\_cidade\_modalidade\_remuneracao | 1 |
| RF04 | favoritar\_e\_listar, favoritar\_vaga\_inexistente, desfavoritar | 3 |
| RF05 | criar\_candidatura\_status\_padrao, criar\_candidatura\_validacoes | 2 |
| RF06 e RF07 | atualizar\_status\_e\_anotacoes, atualizar\_candidatura\_erros | 2 |
| RF08 | listar\_candidaturas\_com\_filtro | 1 |
| RNF01 | home\_e\_saude | 1 |
| Total |  | 17 |

Resultado verificado: `23 passed`; cobertura de `app/__init__.py` (12 instruções), `app/db.py` (21) e `app/routes.py` (156), total 189 e 100%. A cobertura mede as linhas executadas, não a variedade de entradas: os defeitos abaixo existem apesar dos 100%.

**Defeitos encontrados na revisão de qualidade (reproduzidos em 11/12/2026)**

| ID | Título | Como reproduzir | Esperado | Obtido | Severidade |
| --- | --- | --- | --- | --- | --- |
| DEF-001 | Título numérico derruba o cadastro de vaga | POST `/api/vagas` com `"titulo": 123` e demais campos válidos | 400 com mensagem de validação | 500 (AttributeError: int sem método strip, em `routes.py`) | Alta |
| DEF-002 | Bolsa NaN gera erro 500 | POST `/api/vagas` com `remuneracao` NaN (o JSON do Flask aceita NaN) | 400 | 500 (IntegrityError: NOT NULL em `vagas.remuneracao`) | Média |
| DEF-003 | `vaga_id` booleano é aceito | POST `/api/candidaturas` com `{"vaga_id": true}` e a vaga 1 existente | 400 | 201 (true vira 1, pois bool é int em Python) | Baixa |
| DEF-004 | RN04 sem rota que a exercite | Procurar DELETE em `/api/vagas` | Exclusão de vaga com cascata, ou RN04 removida dos requisitos | Nenhuma rota DELETE de vagas | Baixa (requisito sem código) |
| DEF-005 | Pipeline falha ao importar o pacote `app` | Primeira execução do GitHub Actions | `pytest` encontra o pacote e os testes passam | `ModuleNotFoundError: No module named 'app'` (o `pytest` puro não inclui a raiz no caminho de importação) | Alta (pipeline vermelho) |

Tratamento de cada defeito (já aplicado no código): abrir a issue com o rótulo `bug`; criar a branch `fix/DEF-00X-...`; escrever primeiro o teste de regressão que falha; corrigir; abrir o PR com `Closes #n`; mesclar com o CI verde. Direção das correções: DEF-001, exigir que os campos de texto sejam strings antes do `strip`; DEF-002, rejeitar valores não finitos com `math.isfinite`; DEF-003, aceitar apenas `type(vaga_id) is int`; DEF-004, implementar a rota DELETE ou rebaixar RN04 para Could. Foi escolhida a implementação: `DELETE /api/vagas/<id>`, com cascata nos favoritos e candidaturas.

Modelo de issue de defeito:

```markdown
Título: DEF-001 · Título numérico derruba o cadastro de vaga
Requisito: RF01 · Severidade: Alta · Rótulo: bug
Passos para reproduzir: 1) ... 2) ...
Resultado esperado: ...
Resultado obtido: ...
Teste de regressão: test_criar_vaga_titulo_nao_texto
```

**Qualidade no processo (Sommerville, 24.4, p. 678):** verificar antes do check-in (coluna Em revisão), nunca quebrar a construção (pipeline vermelho tem prioridade máxima) e corrigir os problemas quando encontrados (defeito vira issue na hora).

Evidências do critério 5: print do pipeline verde, relatório de cobertura e lista de issues `bug`, abertas e fechadas. **\[preencher\]** links.

## U7 · Sustentação: release, README, ADRs e retomada

A sustentação entrega a release v1.0.0 rastreável, um README que permite rodar o sistema, quatro ADRs e um roteiro de retomada para outra pessoa assumir o projeto.

**Release rastreável**

```bash
git checkout main && git pull
git tag -a v1.0.0 -m "EstagioHub v1.0.0: MVP com busca, favoritos e candidaturas"
git push origin v1.0.0
```

No GitHub: Releases, Draft a new release, escolher a tag `v1.0.0` e colar o `CHANGELOG.md`. Uma release, segundo Sommerville (25.4, p. 714–715), inclui além do executável os arquivos de configuração, os dados e a documentação; aqui: código, `requirements.txt`, variável `ESTAGIOHUB_DB`, README e CHANGELOG. **\[preencher\]** link da release.

**README**

| Seção | Conteúdo |
| --- | --- |
| O que faz | As três funções: buscar, favoritar e acompanhar candidaturas |
| Como rodar | Os comandos da seção U5 |
| Testes | `pytest --cov=app` e a meta de 85% |
| API | Tabela de rotas |
| Documentação | Link para `docs/README.md` (índice do checklist de entrega) |
| Estrutura | `app/`, `tests/`, `docs/`, `scripts/` |
| Autoria | Seu nome **\[preencher\]** |

**ADRs.** As quatro decisões (monólito, Flask, SQLite, CI com cobertura) estão em `docs/adrs/`, no formato de Nygard (2011): contexto, decisão, alternativas e consequências.

**Roteiro de retomada (handover)**

1. Clonar o repositório e subir o ambiente com os comandos do README; `pytest` deve passar.
2. Ler `docs/README.md` (índice) e as ADRs.
3. Mapa do código: `app/__init__.py` (fábrica), `app/db.py` (banco), `app/routes.py` (API), `app/templates/index.html` (interface), `tests/`.
4. Fluxo de trabalho: issue, branch, teste, PR com `Closes #n`, CI verde, merge.
5. Próximos passos: RF09 contas de usuário (reavaliar a ADR-003); RF10 lembretes; RF12 métricas.
6. Pontos de atenção: não há autenticação; `debug=True` em `wsgi.py` é só para desenvolvimento; o arquivo `.sqlite3` fica fora do Git.

Teste do handover: peça a um colega para executar o roteiro do zero, sem ajuda, e anote o tempo e os tropeços; corrija o roteiro. **\[preencher\]** resultado.

O termo de aceite (A11) e as lições aprendidas (A12) estão na seção de gerenciamento; as Fichas 4, 8 e 10 usam este conteúdo.

## Gerenciamento do Projeto Integrador: A01 a A06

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

## Fichas 1 a 10 do Caderno de Dinâmicas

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

O Ciclo 2 (gerenciar, entregar e defender) corre em paralelo: A01 a A12 de 06/12 a 12/12, três iterações e a entrega final.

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
| RN04 | — | ON DELETE CASCADE; DELETE `/api/vagas/<id>` | `excluir_vaga`, `db.py` | def004_excluir_vaga_remove_candidatura_e_favorito | — |

A matriz mostrou uma lacuna: RN04 existia no banco, mas sem rota nem teste (DEF-004); a rota DELETE e o teste foram adicionados. Cadeia completa: problema (U1), BPMN (U2), requisitos (U3), projeto (U4), código e testes (U5 e U6) e release (U7).
