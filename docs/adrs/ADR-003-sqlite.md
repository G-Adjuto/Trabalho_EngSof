# ADR-003: SQLite como banco de dados do MVP

- **Status:** Aceita
- **Contexto:** o ambiente precisa ser reproduzível por terceiros sem instalar servidor de banco.
- **Decisão:** SQLite, com restrições `CHECK`, chaves estrangeiras e `UNIQUE` declaradas no esquema.
- **Alternativas consideradas:** PostgreSQL (descartado nesta versão: exige serviço rodando e configuração).
- **Consequências:** zero configuração e testes rápidos. Limitação para escrita concorrente de muitos usuários; ao implementar contas de usuário (RF09), reavaliar e migrar para PostgreSQL. Como o acesso ao banco está concentrado em `app/db.py` e SQL simples, a migração é de baixo risco.
