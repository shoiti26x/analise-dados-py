"""Resumo da analise de cancelamento de clientes, direto no terminal.

Faz as mesmas contas do notebook (inicial.ipynb), mas sem graficos e sem precisar do Jupyter.
Para rodar: python analise.py
"""

import pandas as pd


def carregar_base(caminho="cancelamentos.csv"):
    """Le a base, tira a coluna de ID e as linhas com informacao vazia."""
    tabela = pd.read_csv(caminho)
    tabela = tabela.drop(columns="CustomerID")
    return tabela.dropna()


def taxa(tabela):
    """Porcentagem de clientes que cancelaram (coluna cancelou = 1)."""
    return tabela["cancelou"].mean()


def sem_fatores_de_risco(tabela):
    """Clientes sem os 3 fatores de risco: contrato mensal, mais de 4 ligacoes e mais de 20 dias de atraso."""
    return tabela[
        (tabela["duracao_contrato"] != "Monthly")
        & (tabela["ligacoes_callcenter"] <= 4)
        & (tabela["dias_atraso"] <= 20)
    ]


def main():
    tabela = carregar_base()

    print(f"Clientes analisados: {len(tabela):,}".replace(",", "."))
    print(f"Taxa de cancelamento: {taxa(tabela):.1%}")

    print("\nCancelamento por tipo de contrato:")
    for contrato, valor in tabela.groupby("duracao_contrato")["cancelou"].mean().items():
        print(f"  {contrato}: {valor:.1%}")

    print("\nFatores de risco:")
    print(f"  Mais de 4 ligacoes ao call center: {taxa(tabela[tabela['ligacoes_callcenter'] > 4]):.1%} cancelaram")
    print(f"  Mais de 20 dias de atraso: {taxa(tabela[tabela['dias_atraso'] > 20]):.1%} cancelaram")

    print(f"\nSem os 3 fatores de risco, a taxa cairia para {taxa(sem_fatores_de_risco(tabela)):.1%}")


if __name__ == "__main__":
    main()
