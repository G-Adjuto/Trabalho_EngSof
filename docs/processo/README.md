# Modelagem do processo de negócio (BPMN)

Notação: BPMN 2.0 (OMG, 2011). Arquivo do diagrama: [`processo-to-be.bpmn`](processo-to-be.bpmn). Abra no **Bizagi Modeler** (Arquivo → Importar → BPMN) ou em qualquer editor BPMN (por exemplo, bpmn.io). Exporte como PNG para os slides.

## AS-IS: como o estudante busca estágio hoje

```mermaid
flowchart LR
    A([Decide buscar estágio]) --> B[Procura em vários sites e grupos]
    B --> C[Compara vagas na cabeça ou em notas]
    C --> D{Vaga interessante?}
    D -- Não --> B
    D -- Sim --> E[Candidata-se no canal da empresa]
    E --> F[Anota em planilha ou esquece]
    F --> G{Lembra de acompanhar?}
    G -- Não --> H([Perde prazo ou retorno])
    G -- Sim --> I([Atualiza planilha manualmente])
```

Problemas: busca dispersa, sem filtros padronizados, acompanhamento manual e sujeito a esquecimento.

## TO-BE: com o EstagioHub

```mermaid
flowchart LR
    A([Decide buscar estágio]) --> B[Buscar vagas no EstagioHub]
    B --> C[Aplicar filtros]
    C --> D{Vaga interessante?}
    D -- Não --> B
    D -- Sim --> E[Registrar candidatura: interessado]
    E --> F[Candidatar-se no canal da empresa]
    F --> G[Atualizar etapa e anotações no quadro]
    G --> H{Processo encerrado?}
    H -- Não --> G
    H -- Sim --> I([Resultado registrado])
```

## Ganhos esperados

| Problema no AS-IS | Solução no TO-BE | Requisito |
|---|---|---|
| Busca dispersa e sem filtros | Busca única com filtros combinados | RF02, RF03 |
| Candidaturas esquecidas | Registro com status | RF05, RF06 |
| Falta de visão do funil | Quadro por etapa | RF08 |
