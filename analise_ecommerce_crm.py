# -*- coding: utf-8 -*-
"""
Análise de E-commerce / CRM — NumPy, Pandas e Seaborn/Matplotlib
Projetado para execução direta no PowerShell / terminal Windows.

Execução:
    python analise_ecommerce_crm.py
Se necessário para acentos no console antigo do Windows:
    $env:PYTHONUTF8 = "1"; python analise_ecommerce_crm.py
"""

import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Gera a imagem sem travar o terminal com janela interativa
import matplotlib.pyplot as plt
import seaborn as sns

# Garante saída UTF-8 no console do Windows quando suportado
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def tabela_grade(df: pd.DataFrame) -> str:
    """Formata um DataFrame em grade simples com linhas horizontais e verticais."""
    cols = list(df.columns)
    rows = [[str(v) for v in row] for row in df.to_numpy()]
    larguras = [
        max(len(col), *(len(r[i]) for r in rows))
        for i, col in enumerate(cols)
    ]

    sep = "+" + "+".join("-" * (w + 2) for w in larguras) + "+"
    fmt_linha = lambda vals: "|" + "|".join(f" {v:<{w}} " for v, w in zip(vals, larguras)) + "|"

    linhas = [sep, fmt_linha(cols), sep]
    linhas.extend(fmt_linha(r) for r in rows)
    linhas.append(sep)
    return "\n".join(linhas)


def main() -> None:
    # --------------------------------------------------------------------------
    # 1. Geração da base simulada (500 usuários)
    # --------------------------------------------------------------------------
    rng = np.random.default_rng(42)
    n_usuarios = 500

    # Colunas: [visitas, minutos_sessao, itens_carrinho, valor_compra]
    visitas = rng.integers(1, 25, size=n_usuarios)
    minutos = np.round(rng.gamma(shape=2.5, scale=4.0, size=n_usuarios), 1)
    itens_carrinho = rng.poisson(lam=2.2, size=n_usuarios)

    # Compra base influenciada por visitas e itens no carrinho; parte dos usuários não compra (0.0)
    compra_potencial = (
        visitas * 12.0
        + itens_carrinho * 45.0
        + rng.normal(0, 30, size=n_usuarios)
    )
    comprou = (itens_carrinho > 0) & (rng.random(n_usuarios) < 0.65)
    valor_compra = np.where(comprou, np.clip(compra_potencial, 20.0, None), 0.0).round(2)

    dados = np.column_stack([visitas, minutos, itens_carrinho, valor_compra])
    colunas = ["visitas", "minutos", "itens", "compra"]

    # Validação de higiene numérica
    assert np.isfinite(dados).all(), "Há NaN ou inf na base!"

    print("=" * 68)
    print(" 1. VISÃO GERAL DA BASE")
    print("=" * 68)
    print(f"Shape da base: {dados.shape} | dtype: {dados.dtype}")

    medias_gerais = dados.mean(axis=0)
    medianas_gerais = np.median(dados, axis=0)

    compradores = dados[:, 3] > 0
    ticket_medio = float(dados[compradores, 3].mean())
    taxa_conversao = float(compradores.mean() * 100)

    for nome, med, p50 in zip(colunas, medias_gerais, medianas_gerais):
        print(f"{nome:<8} -> média: {med:6.2f} | mediana: {p50:6.2f}")

    print(f"\nTaxa de conversão: {taxa_conversao:.1f}%")
    print(f"Ticket médio (apenas compradores): R$ {ticket_medio:.2f}")

    # --------------------------------------------------------------------------
    # 2. Segmentação
    # --------------------------------------------------------------------------
    print("\n" + "=" * 68)
    print(" 2. SEGMENTAÇÃO DE USUÁRIOS")
    print("=" * 68)
    visitas_col = dados[:, 0]
    minutos_col = dados[:, 1]
    itens_col = dados[:, 2]
    compra_col = dados[:, 3]

    # Top 20% em compras (percentil 80 entre quem comprou)
    corte_alto_valor = float(np.percentile(compra_col[compra_col > 0], 80))
    alto_valor = compra_col >= corte_alto_valor

    # Visitantes engajados sem compra
    mediana_visitas = float(np.median(visitas_col))
    mediana_minutos = float(np.median(minutos_col))
    engajados_sem_compra = (
        (compra_col == 0)
        & ((visitas_col >= mediana_visitas) | (minutos_col >= mediana_minutos))
        & (itens_col > 0)
    )

    resumo = pd.DataFrame(
        {
            "Geral": dados.mean(axis=0),
            "Alto Valor": dados[alto_valor].mean(axis=0),
            "Engajados s/ Compra": dados[engajados_sem_compra].mean(axis=0),
        },
        index=colunas,
    ).round(2)

    print(f"Corte de Alto Valor (P80 dos compradores): R$ {corte_alto_valor:.2f}")
    print(
        f"Qtd -> Alto Valor: {int(alto_valor.sum())} | "
        f"Engajados s/ Compra: {int(engajados_sem_compra.sum())}\n"
    )
    print(resumo)

    # --------------------------------------------------------------------------
    # 3. Correlação e Heatmap (salvo em PNG)
    # --------------------------------------------------------------------------
    print("\n" + "=" * 68)
    print(" 3. MATRIZES DE CORRELAÇÃO (PEARSON)")
    print("=" * 68)
    corr = np.corrcoef(dados, rowvar=False)
    df_corr = pd.DataFrame(corr, index=colunas, columns=colunas).round(3)
    print("Base completa:")
    print(df_corr)

    corr_comp = np.corrcoef(dados[compradores], rowvar=False)
    df_corr_comp = pd.DataFrame(corr_comp, index=colunas, columns=colunas).round(3)
    print("\nApenas compradores:")
    print(df_corr_comp)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    sns.heatmap(df_corr, annot=True, vmin=-1, vmax=1, cmap="coolwarm", ax=axes[0])
    axes[0].set_title("Correlação — Todos os usuários")

    sns.heatmap(df_corr_comp, annot=True, vmin=-1, vmax=1, cmap="coolwarm", ax=axes[1])
    axes[1].set_title("Correlação — Apenas compradores")

    plt.tight_layout()
    arquivo_grafico = "correlacao_ecommerce.png"
    plt.savefig(arquivo_grafico, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"\nHeatmap salvo em: {arquivo_grafico}")

    # --------------------------------------------------------------------------
    # 4. Fechamento Executivo e Plano de Ação
    # --------------------------------------------------------------------------
    total_usuarios = dados.shape[0]
    total_compradores = int(compradores.sum())
    receita_total = float(dados[:, 3].sum())
    receita_alto_valor = float(dados[alto_valor, 3].sum())
    share_alto_valor = (receita_alto_valor / receita_total) * 100 if receita_total > 0 else 0.0

    r_minutos_compra = float(corr_comp[1, 3])
    r_itens_compra = float(corr_comp[2, 3])
    driver_principal = (
        "itens no carrinho"
        if abs(r_itens_compra) >= abs(r_minutos_compra)
        else "tempo de sessão"
    )

    print("\n" + "=" * 68)
    print(" 4. RESUMO EXECUTIVO (E-COMMERCE)")
    print("=" * 68)
    print(f"Usuários analisados        : {total_usuarios}")
    print(f"Taxa de conversão          : {taxa_conversao:.1f}% ({total_compradores} compradores)")
    print(f"Ticket médio (compradores) : R$ {ticket_medio:.2f}")
    print(f"Receita total              : R$ {receita_total:,.2f}")
    print(f"Share dos Alto Valor       : {share_alto_valor:.1f}% da receita")
    print(f"Corr. compra (compradores) : minutos={r_minutos_compra:.2f} | itens={r_itens_compra:.2f}")
    print(f"Principal alavanca numérica: {driver_principal}")

    plano_acao = pd.DataFrame(
        [
            {
                "Área": "Marketing",
                "Segmento / Evidência": "Clientes de Alto Valor (top 20% dos compradores)",
                "Ação recomendada": "Programa de fidelidade, acesso antecipado e curadoria em vez de desconto genérico.",
                "Como medir sucesso": "Retenção (recompra) e margem bruta do segmento.",
            },
            {
                "Área": "Produto / CRM",
                "Segmento / Evidência": "Visitantes Engajados sem Compra (compra == 0, com itens/tempo)",
                "Ação recomendada": "Recuperação de carrinho com gatilho claro (frete progressivo ou cupom temporário).",
                "Como medir sucesso": "Taxa de recuperação de carrinho e conversão do grupo.",
            },
            {
                "Área": "UX / Checkout",
                "Segmento / Evidência": "Correlação de itens e minutos com compra",
                "Ação recomendada": "Teste A/B simplificando etapas do carrinho e exibindo frete/prazo antes do fechamento.",
                "Como medir sucesso": "Queda no abandono de checkout e alta no ticket médio.",
            },
        ]
    )

    print("\n=== PLANO DE AÇÃO POR ÁREA ===")
    print(tabela_grade(plano_acao))


if __name__ == "__main__":
    main()
