# Histórias de usuário e critérios de aceitação

Formato de Cohn (*User Stories Applied*, 2004): "Como [persona], quero [ação] para [benefício]". Critérios no formato Dado/Quando/Então.

## HU01 · Cadastrar vaga (RF01) · Must
Como coordenador de estágios, quero cadastrar uma vaga com seus dados para que estudantes possam encontrá-la.
- Dado que informei título, empresa, área, modalidade e cidade, quando envio o cadastro, então a vaga é criada e recebe um identificador.
- Dado que deixei um campo obrigatório vazio, quando envio, então recebo erro 400 listando os campos ausentes.
- Dado que informei modalidade fora de presencial, hibrido e remoto, então recebo erro 400.
- Dado que informei bolsa negativa ou não numérica, então recebo erro 400.

## HU02 · Buscar por texto (RF02) · Must
Como estudante, quero buscar vagas por palavra-chave para achar oportunidades sobre uma tecnologia.
- Dado que existem vagas, quando busco "pandas", então só aparecem vagas com o termo no título, na empresa ou na descrição.
- Dado que não informei filtro, quando listo, então vejo todas as vagas, da mais recente para a mais antiga.

## HU03 · Filtrar vagas (RF03) · Must
Como estudante, quero combinar filtros de área, cidade, modalidade e bolsa mínima para ver só vagas aderentes.
- Dado que filtrei por área e modalidade, então só aparecem vagas que atendem aos dois critérios.
- Dado que informei bolsa mínima não numérica, então recebo erro 400.
- A comparação de área e cidade ignora maiúsculas e minúsculas.

## HU04 · Favoritar vagas (RF04) · Should
Como estudante, quero guardar vagas favoritas para revisitar depois.
- Dado uma vaga existente, quando favorito duas vezes, então continua um único favorito.
- Dado uma vaga inexistente, quando favorito, então recebo 404.
- Quando desfavorito, a vaga some da lista de favoritos.

## HU05 · Registrar candidatura (RF05) · Must
Como estudante, quero registrar que me candidatei a uma vaga para não perder o controle.
- Dado uma vaga existente, quando registro a candidatura, então ela nasce com status "interessado".
- Dado que já existe candidatura para a vaga, então recebo 409.
- Dado vaga inexistente, então recebo 404.

## HU06 · Acompanhar etapas (RF06, RF07, RF08) · Must/Should
Como estudante, quero mover minha candidatura entre etapas e anotar detalhes para saber onde estou em cada processo.
- Dado uma candidatura, quando mudo o status para "entrevista", então a mudança é salva e a data de atualização muda.
- Dado um status fora das 5 etapas, então recebo 400.
- Dado que não informei status nem anotações, então recebo 400.
- Na página inicial, cada candidatura aparece na coluna do seu status.

## Definição de pronto (DoD)

Uma história só é "Concluída" quando: código em branch com pull request revisado, testes automatizados passando no pipeline, critérios de aceitação verificados, card movido para Concluído no quadro.
