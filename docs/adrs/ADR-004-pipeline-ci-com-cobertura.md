# ADR-004: Integração contínua com cobertura mínima de 85%

- **Status:** Aceita
- **Contexto:** o critério de qualidade pede suíte de testes passando em pipeline e cobertura medida.
- **Decisão:** GitHub Actions executa `pytest --cov=app --cov-fail-under=85` em todo push na `main` e em todo pull request.
- **Alternativas consideradas:** rodar testes só localmente (descartado: sem evidência verificável por terceiros); meta de 100% (descartada como regra do pipeline, porque o custo de manter a meta sobe sem aumentar a confiança na mesma proporção).
- **Consequências:** pull requests com testes quebrados ou cobertura abaixo de 85% não devem ser mesclados. Referências: Humble e Farley, *Continuous Delivery*, 2010; Beck, *TDD: Desenvolvimento Guiado por Testes*, 2010 (edição em português).
