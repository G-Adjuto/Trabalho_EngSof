# Requisitos e priorização MoSCoW (Etapa U2)

Priorização pelo método MoSCoW (Clegg e Barker, *CASE Method Fast-Track*, 1994, base do DSDM). Critério: o que o MVP precisa ter para resolver a dor central (buscar e acompanhar).

## Requisitos funcionais

| ID | Requisito | MoSCoW | Entregue em |
|---|---|---|---|
| RF01 | Cadastrar vaga com título, empresa, área, modalidade, cidade, bolsa e descrição | Must | v1.0 |
| RF02 | Listar vagas e buscar por texto livre | Must | v1.0 |
| RF03 | Filtrar vagas por área, cidade, modalidade e bolsa mínima, combinando filtros | Must | v1.0 |
| RF04 | Favoritar e desfavoritar vagas e listar favoritas | Should | v1.0 |
| RF05 | Registrar candidatura em uma vaga (uma por vaga) | Must | v1.0 |
| RF06 | Mover candidatura entre as etapas: interessado, candidatado, entrevista, aprovado, reprovado | Must | v1.0 |
| RF07 | Registrar anotações em cada candidatura | Should | v1.0 |
| RF08 | Visualizar candidaturas em quadro por etapa | Should | v1.0 |
| RF09 | Autenticação e contas de usuário | Could | Backlog |
| RF10 | Lembretes de prazo por e-mail | Could | Backlog |
| RF11 | Importar vagas automaticamente de sites externos | Won't (nesta versão) | Backlog |
| RF12 | Painel de métricas do funil (taxa de entrevistas) | Won't (nesta versão) | Backlog |

## Requisitos não funcionais

| ID | Requisito | MoSCoW | Verificação |
|---|---|---|---|
| RNF01 | Rodar localmente com um comando após instalar dependências | Must | README, passo a passo |
| RNF02 | Respostas da API em JSON com códigos HTTP corretos (400, 404, 409) | Must | Testes automatizados |
| RNF03 | Cobertura de testes de pelo menos 85% | Must | `--cov-fail-under=85` no pipeline |
| RNF04 | Persistência em SQLite sem configuração externa | Must | Código `app/db.py` |
| RNF05 | Interface usável em tela de celular | Could | Layout fluido na página inicial |

## Regras de negócio

- RN01: modalidade só aceita `presencial`, `hibrido` ou `remoto`.
- RN02: a bolsa não pode ser negativa.
- RN03: cada vaga tem no máximo uma candidatura.
- RN04: apagar uma vaga remove seus favoritos e candidaturas (integridade referencial).

## Mapa de requisitos

```mermaid
mindmap
  root((EstagioHub))
    Vagas
      RF01 Cadastrar
      RF02 Buscar por texto
      RF03 Filtrar
    Favoritos
      RF04 Favoritar
    Candidaturas
      RF05 Registrar
      RF06 Mudar etapa
      RF07 Anotações
      RF08 Quadro
    Futuro
      RF09 Contas
      RF10 Lembretes
      RF11 Importação
      RF12 Métricas
```

![Mapa de requisitos](img/mapa-de-requisitos.png)

## Referências

- Clegg, D.; Barker, R. *CASE Method Fast-Track: A RAD Approach*. Addison-Wesley, 1994.
- Sommerville, I. *Engenharia de Software*. 10. ed. Pearson, 2018 (requisitos funcionais e não funcionais).
