# Modelo de dados

Implementado em `app/db.py`.

```mermaid
erDiagram
    VAGAS ||--o| FAVORITOS : "pode ser"
    VAGAS ||--o| CANDIDATURAS : "pode ter"
    VAGAS {
        int id PK
        text titulo
        text empresa
        text area
        text modalidade "presencial | hibrido | remoto"
        text cidade
        real remuneracao
        text descricao
        text criada_em
    }
    FAVORITOS {
        int vaga_id PK,FK
    }
    CANDIDATURAS {
        int id PK
        int vaga_id FK "UNIQUE"
        text status "interessado | candidatado | entrevista | aprovado | reprovado"
        text anotacoes
        text atualizada_em
    }
```

![Modelo de dados](img/modelo-de-dados.png)

## Restrições

- `modalidade` e `status` têm `CHECK` no banco, além da validação na API (defesa em duas camadas).
- `candidaturas.vaga_id` é `UNIQUE`: uma candidatura por vaga (RN03).
- Chaves estrangeiras com `ON DELETE CASCADE` e `PRAGMA foreign_keys = ON` (RN04).
