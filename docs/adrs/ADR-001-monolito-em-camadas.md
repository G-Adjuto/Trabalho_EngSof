# ADR-001: Arquitetura monolítica em camadas

- **Status:** Aceita
- **Contexto:** o sistema tem escopo pequeno, uma única pessoa desenvolvendo e prazo de poucas semanas. Era preciso escolher entre monólito e serviços separados.
- **Decisão:** um único aplicativo com camadas de rotas e de dados, implantável como um processo só.
- **Alternativas consideradas:** microsserviços (descartado: custo de infraestrutura e coordenação sem benefício neste tamanho); aplicação só com front-end e armazenamento local (descartado: não demonstra API nem persistência real).
- **Consequências:** implantação e testes simples. Se o produto crescer, será necessário extrair módulos (Fowler, "MonolithFirst", 2015, recomenda começar pelo monólito).
- **Formato:** Nygard, "Documenting Architecture Decisions", 2011.
