"""Gera o gráfico de burndown a partir de docs/gestao/burndown.csv.

Uso: python scripts/burndown.py
Requer: pip install matplotlib
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
ENTRADA = RAIZ / "docs" / "gestao" / "burndown.csv"
SAIDA = RAIZ / "docs" / "gestao" / "burndown.png"


def ler():
    datas, ideal, real = [], [], []
    with ENTRADA.open(encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            datas.append(linha["data"][5:])
            ideal.append(float(linha["restante_ideal"]))
            real.append(float(linha["restante_real"]) if linha["restante_real"] else None)
    return datas, ideal, real


def main():
    datas, ideal, real = ler()
    plt.figure(figsize=(8, 4.5))
    plt.plot(datas, ideal, marker="o", label="Ideal", linestyle="--")
    pontos = [(d, r) for d, r in zip(datas, real) if r is not None]
    if pontos:
        plt.plot([p[0] for p in pontos], [p[1] for p in pontos], marker="o", label="Real")
    plt.title("Burndown do EstagioHub (pontos restantes)")
    plt.xlabel("Dia")
    plt.ylabel("Pontos restantes")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(SAIDA, dpi=150)
    print(f"Gráfico salvo em {SAIDA}")


if __name__ == "__main__":
    main()
