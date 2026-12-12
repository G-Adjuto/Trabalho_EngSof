# Diagramas UML

Notação UML 2 (Larman, *Utilizando UML e Padrões*, 3. ed., Bookman, 2007). Os diagramas estão em Mermaid, que o GitHub renderiza direto no navegador.

## Casos de uso

```mermaid
flowchart LR
    E((Estudante))
    C((Coordenador de estágios))
    subgraph EstagioHub
        UC1([Buscar e filtrar vagas])
        UC2([Favoritar vaga])
        UC3([Registrar candidatura])
        UC4([Atualizar etapa e anotações])
        UC5([Cadastrar vaga])
    end
    E --> UC1
    E --> UC2
    E --> UC3
    E --> UC4
    C --> UC5
```

![Casos de uso](img/uml-casos-de-uso.png)

## Classes (domínio)

```mermaid
classDiagram
    class Vaga {
        +int id
        +str titulo
        +str empresa
        +str area
        +Modalidade modalidade
        +str cidade
        +float remuneracao
        +str descricao
    }
    class Candidatura {
        +int id
        +Status status
        +str anotacoes
        +datetime atualizadaEm
        +atualizar(status, anotacoes)
    }
    class Favorito
    class Modalidade {
        <<enumeration>>
        presencial
        hibrido
        remoto
    }
    class Status {
        <<enumeration>>
        interessado
        candidatado
        entrevista
        aprovado
        reprovado
    }
    Vaga "1" --> "0..1" Candidatura
    Vaga "1" --> "0..1" Favorito
    Vaga --> Modalidade
    Candidatura --> Status
```

![Classes](img/uml-classes.png)

## Sequência: registrar candidatura e mudar de etapa (RF05, RF06)

```mermaid
sequenceDiagram
    actor E as Estudante
    participant UI as Página (JavaScript)
    participant API as Flask (routes.py)
    participant DB as SQLite
    E->>UI: Clica em "Acompanhar candidatura"
    UI->>API: POST /api/candidaturas {vaga_id}
    API->>DB: vaga existe? candidatura já existe?
    DB-->>API: sim / não
    API->>DB: INSERT candidaturas (status interessado)
    API-->>UI: 201 candidatura
    E->>UI: Seleciona etapa "entrevista"
    UI->>API: PATCH /api/candidaturas/{id} {status}
    API->>DB: UPDATE status, atualizada_em
    API-->>UI: 200 candidatura atualizada
    UI-->>E: Card muda de coluna no quadro
```

![Sequência](img/uml-sequencia.png)

## Estados da candidatura

```mermaid
stateDiagram-v2
    [*] --> interessado
    interessado --> candidatado
    candidatado --> entrevista
    entrevista --> aprovado
    entrevista --> reprovado
    candidatado --> reprovado
    aprovado --> [*]
    reprovado --> [*]
```

![Estados](img/uml-estados.png)

A API permite qualquer transição (o estudante pode corrigir um erro de registro). O diagrama mostra o fluxo esperado.
