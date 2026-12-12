# ADR-002: Flask com fábrica de aplicação

- **Status:** Aceita
- **Contexto:** o projeto usa Python (linguagem das aulas). Era preciso um framework web pequeno, com boa testabilidade.
- **Decisão:** Flask com a função `create_app(config)`, que recebe configuração e registra o blueprint de rotas.
- **Alternativas consideradas:** Django (descartado: traz ORM, autenticação e painel administrativo que o MVP não usa); FastAPI (boa opção, descartada por exigir mais dependências e conceitos para o mesmo resultado).
- **Consequências:** cada teste cria um app com banco temporário próprio, sem estado compartilhado. O custo é escrever SQL manualmente, aceitável para 3 tabelas.
