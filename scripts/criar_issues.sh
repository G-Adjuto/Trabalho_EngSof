#!/usr/bin/env bash
# Cria no GitHub uma issue para cada item do backlog (docs/requisitos/backlog.csv).
# Pré-requisitos: GitHub CLI (gh) instalado e autenticado (gh auth login),
# e rodar dentro do repositório já conectado ao GitHub.
set -euo pipefail

CSV="docs/requisitos/backlog.csv"

gh label create must   --color d73a4a --description "MoSCoW: Must"   2>/dev/null || true
gh label create should --color fbca04 --description "MoSCoW: Should" 2>/dev/null || true
gh label create could  --color 0e8a16 --description "MoSCoW: Could"  2>/dev/null || true
gh label create wont   --color 6a737d --description "MoSCoW: Won't (nesta versão)" 2>/dev/null || true
gh label create bug    --color b60205 --description "Defeito" 2>/dev/null || true
gh label create mudanca --color 5319e7 --description "Mudança de escopo" 2>/dev/null || true

tail -n +2 "$CSV" | while IFS=, read -r id titulo requisito moscow pontos iteracao status; do
  rotulo=$(echo "$moscow" | tr '[:upper:]' '[:lower:]' | sed "s/'//g")
  gh issue create \
    --title "$id · $titulo" \
    --label "$rotulo" \
    --body "Requisito: $requisito
MoSCoW: $moscow
Pontos: $pontos
Iteração: $iteracao

Critérios de aceitação: ver docs/requisitos/historias.md."
done

# Issues dos defeitos encontrados na revisão de qualidade (já corrigidos no código;
# feche cada uma referenciando o commit ou PR da correção, por exemplo "Closes #N").
gh issue create --label bug --title "DEF-001 · Título numérico derruba o cadastro de vaga" \
  --body "POST /api/vagas com titulo numérico retornava 500 (AttributeError em strip). Esperado: 400. Teste: tests/test_regressao_defeitos.py."
gh issue create --label bug --title "DEF-002 · Remuneração NaN gera erro 500" \
  --body "POST /api/vagas com remuneracao NaN retornava 500 (IntegrityError NOT NULL). Esperado: 400. Teste: tests/test_regressao_defeitos.py."
gh issue create --label bug --title "DEF-003 · vaga_id booleano é aceito em candidaturas" \
  --body "POST /api/candidaturas com vaga_id true retornava 201 (bool é int em Python). Esperado: 400. Teste: tests/test_regressao_defeitos.py."
gh issue create --label bug --title "DEF-004 · RN04 sem rota que a exercite" \
  --body "O requisito RN04 (cascata ao excluir vaga) existia no banco, sem rota DELETE. Implementado DELETE /api/vagas/<id>. Teste: tests/test_regressao_defeitos.py."
gh issue create --label bug --title "DEF-005 · Pipeline falha ao importar o pacote app" \
  --body "pytest no GitHub Actions falhava com ModuleNotFoundError: No module named app. Corrigido com pytest.ini (pythonpath = .)."
