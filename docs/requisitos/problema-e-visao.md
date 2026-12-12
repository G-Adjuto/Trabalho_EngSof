# Problema e visão do produto (Etapa U1)

## Problema

Estudantes de Ciência da Computação procuram estágio em vários lugares ao mesmo tempo (sites de vagas, LinkedIn, grupos de mensagens, murais da faculdade, indicações). Isso gera três dores:

1. **Busca dispersa:** a mesma vaga aparece em vários canais e os filtros que importam para o estudante (área, modalidade, cidade, bolsa) nem sempre existem.
2. **Acompanhamento informal:** candidaturas ficam em planilhas, notas ou na memória. Prazos e etapas se perdem.
3. **Falta de visão do funil:** o estudante não sabe quantas candidaturas fez, em que etapa cada uma está e quais vagas guardou para depois.

## Quem sente o problema

| Persona | Contexto | Necessidade |
|---|---|---|
| Estudante de CC (principal) | 3º ao 7º semestre, busca primeiro estágio ou troca de estágio | Encontrar vagas aderentes e acompanhar candidaturas em um só lugar |
| Coordenação de estágios (secundária) | Recebe vagas de empresas parceiras | Publicar vagas de forma padronizada (fora do escopo do MVP, entra como cadastro simples de vagas) |

## Visão

> Para estudantes de Ciência da Computação que procuram estágio, o **EstagioHub** é um sistema web que reúne vagas, permite buscar com filtros relevantes e acompanhar cada candidatura em um quadro por etapas. Diferente de planilhas e de listas de vagas genéricas, ele liga a busca ao acompanhamento.

## Objetivos mensuráveis do MVP

- O estudante encontra uma vaga com até 3 filtros combinados em menos de 1 minuto.
- Toda candidatura registrada tem status e pode ser movida entre 5 etapas.
- A suíte de testes cobre pelo menos 85% do código (medido no pipeline).

## Fora do escopo do MVP

Autenticação e múltiplos usuários, integração automática com sites de vagas, envio de currículo, notificações por e-mail. Ficam no backlog como *Won't have* desta versão (ver `requisitos.md`).

## Referências

- Pressman, R.; Maxim, B. *Engenharia de Software: uma abordagem profissional*. 9. ed. AMGH, 2021 (levantamento e visão do problema).
- Wiegers, K.; Beatty, J. *Software Requirements*. 3. ed. Microsoft Press, 2013 (documento de visão, escopo).
