# -*- coding: utf-8 -*-
"""
Análise de E-commerce / CRM — Versão Interativa (v2)
Permite que o usuário escolha:
  1. Rodar com a base simulada padrão (500 usuários)
  2. Ajustar os parâmetros da simulação (usuários, taxa de conversão, pesos, corte P80)
  3. Digitar manualmente suas próprias métricas de campanha/e-commerce para cálculo rápido

Execução no PowerShell:
    python analise_ecommerce_crm_v2.py
Se necessário para acentos no console antigo do Windows:
    $env:PYTHONUTF8 = "1"; python analise_ecommerce_crm_v2.py
"""

import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Salva a imagem sem travar o terminal
import matplotlib.pyplot as plt
import seaborn as sns

# Garante saída UTF-8 no console do Windows quando suportado
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def ler_float(mensagem: str, padrao: float) -> float:
    """Lê um número float com valor padrão caso o usuário pressione Enter."""
    while True:
        bruto = input(f"{mensagem} [{padrao}]: ").strip().replace(",", ".")
        if not bruto:
            return padrao
        try:
            valor = float(bruto)
            if valor < 0:
                print("  -> Informe um valor maior ou igual a zero.")
                continue
            return valor
        except ValueError:
            print("  -> Valor inválido. Digite um número (ex.: 1500 ou 12.5).")


def ler_int(mensagem: str, padrao: int, minimo: int = 1) -> int:
    """Lê um número inteiro com valor padrão caso o usuário pressione Enter."""
    while True:
        bruto = input(f"{mensagem} [{padrao}]: ").strip()
        if not bruto:
            return padrao
        try:
            valor = int(bruto)
            if valor < minimo:
                print(f"  -> Informe um inteiro >= {minimo}.")
                continue
            return valor
        except ValueError:
            print("  -> Valor inválido. Digite um número inteiro.")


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


def gerar_base_simulada(
    n_usuarios: int = 500,
    semente: int = 42,
    prob_compra: float = 0.65,
    peso_visita: float = 12.0,
    peso_item: float = 45.0,
) -> np.ndarray:
    """Gera matriz [visitas, minutos_sessao, itens_carrinho, valor_compra]."""
    rng = np.random.default_rng(semente)
    visitas = rng.integers(1, 25, size=n_usuarios)
    minutos = np.round(rng.gamma(shape=2.5, scale=4.0, size=n_usuarios), 1)
    itens_carrinho = rng.poisson(lam=2.2, size=n_usuarios)

    compra_potencial = (
        visitas * peso_visita
        + itens_carrinho * peso_item
        + rng.normal(0, 30, size=n_usuarios)
    )
    comprou = (itens_carrinho > 0) & (rng.random(n_usuarios) < prob_compra)
    valor_compra = np.where(comprou, np.clip(compra_potencial, 20.0, None), 0.0).round(2)

    return np.column_stack([visitas, minutos, itens_carrinho, valor_compra])


def executar_analise_base(dados: np.ndarray, percentil_alto_valor: float = 80.0) -> None:
    """Executa toda a análise de e-commerce/CRM sobre a matriz `dados`."""
    colunas = ["visitas", "minutos", "itens", "compra"]
    assert np.isfinite(dados).all(), "Há NaN ou inf na base!"

    print("\n" + "=" * 68)
    print(" 1. VISÃO GERAL DA BASE")
    print("=" * 68)
    print(f"Shape da base: {dados.shape} | dtype: {dados.dtype}")

    medias_gerais = dados.mean(axis=0)
    medianas_gerais = np.median(dados, axis=0)

    compradores = dados[:, 3] > 0
    if compradores.sum() == 0:
        print("Nenhum comprador encontrado nessa simulação. Tente aumentar a taxa de compra.")
        return

    ticket_medio = float(dados[compradores, 3].mean())
    taxa_conversao = float(compradores.mean() * 100)

    for nome, med, p50 in zip(colunas, medias_gerais, medianas_gerais):
        print(f"{nome:<8} -> média: {med:6.2f} | mediana: {p50:6.2f}")

    print(f"\nTaxa de conversão: {taxa_conversao:.1f}%")
    print(f"Ticket médio (apenas compradores): R$ {ticket_medio:.2f}")

    # Segmentação
    print("\n" + "=" * 68)
    print(" 2. SEGMENTAÇÃO DE USUÁRIOS")
    print("=" * 68)
    visitas_col = dados[:, 0]
    minutos_col = dados[:, 1]
    itens_col = dados[:, 2]
    compra_col = dados[:, 3]

    corte_alto_valor = float(np.percentile(compra_col[compra_col > 0], percentil_alto_valor))
    alto_valor = compra_col >= corte_alto_valor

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
            "Alto Valor": dados[alto_valor].mean(axis=0) if alto_valor.any() else np.zeros(4),
            "Engajados s/ Compra": (
                dados[engajados_sem_compra].mean(axis=0)
                if engajados_sem_compra.any()
                else np.zeros(4)
            ),
        },
        index=colunas,
    ).round(2)

    print(f"Corte de Alto Valor (P{int(percentil_alto_valor)} dos compradores): R$ {corte_alto_valor:.2f}")
    print(
        f"Qtd -> Alto Valor: {int(alto_valor.sum())} | "
        f"Engajados s/ Compra: {int(engajados_sem_compra.sum())}\n"
    )
    print(resumo)

    # Correlação e Heatmap
    print("\n" + "=" * 68)
    print(" 3. MATRIZES DE CORRELAÇÃO (PEARSON)")
    print("=" * 68)
    corr = np.corrcoef(dados, rowvar=False)
    df_corr = pd.DataFrame(corr, index=colunas, columns=colunas).round(3)
    print("Base completa:")
    print(df_corr)

    if compradores.sum() > 1:
        corr_comp = np.corrcoef(dados[compradores], rowvar=False)
        df_corr_comp = pd.DataFrame(corr_comp, index=colunas, columns=colunas).round(3)
        print("\nApenas compradores:")
        print(df_corr_comp)
    else:
        corr_comp = np.zeros((4, 4))
        df_corr_comp = pd.DataFrame(corr_comp, index=colunas, columns=colunas)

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

    # Fechamento executivo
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
                "Segmento / Evidência": f"Clientes de Alto Valor (top {int(100 - percentil_alto_valor)}% dos compradores)",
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


def calculadora_metricas_manual() -> None:
    """Permite ao usuário digitar suas próprias métricas e ver os KPIs na hora."""
    print("\n" + "=" * 68)
    print(" CALCULADORA INTERATIVA DE MÉTRICAS DE MARKETING / E-COMMERCE")
    print(" (Pressione Enter para usar o valor padrão entre colchetes)")
    print("=" * 68)

    impressoes = ler_float("Impressões", 100000)
    cliques = ler_float("Cliques", 3500)
    conversoes = ler_float("Conversões (compras)", 140)
    custo = ler_float("Investimento / Custo (R$)", 4200.0)
    receita = ler_float("Receita gerada (R$)", 28000.0)

    def div(num: float, den: float) -> float:
        return (num / den) if den != 0 else 0.0

    ctr = div(cliques, impressoes) * 100
    cvr = div(conversoes, cliques) * 100
    cpc = div(custo, cliques)
    cpm = div(custo, impressoes) * 1000
    cpa = div(custo, conversoes)
    ticket_medio = div(receita, conversoes)
    roas = div(receita, custo)
    roi = div(receita - custo, custo) * 100

    print("\n" + "-" * 68)
    print(" RESULTADOS OBTIDOS")
    print("-" * 68)
    print(f"CTR (Taxa de cliques)     : {ctr:8.2f}%")
    print(f"CVR (Taxa de conversão)   : {cvr:8.2f}%")
    print(f"CPC (Custo por clique)    : R$ {cpc:7.2f}")
    print(f"CPM (Custo p/ mil impr.)  : R$ {cpm:7.2f}")
    print(f"CPA (Custo p/ conversão)  : R$ {cpa:7.2f}")
    print(f"Ticket médio              : R$ {ticket_medio:,.2f}")
    print(f"ROAS (Retorno s/ mídia)   : {roas:8.2f}x")
    print(f"ROI (Retorno líquido %)   : {roi:8.2f}%")


def main() -> None:
    print("=" * 68)
    print(" LABORATÓRIO E-COMMERCE / MARKETING — MENU INTERATIVO")
    print("=" * 68)
    print("1 - Rodar análise completa com base simulada padrão (500 usuários)")
    print("2 - Personalizar parâmetros da simulação e rodar análise completa")
    print("3 - Digitar minhas próprias métricas de campanha / e-commerce")
    print("0 - Sair")

    opcao = input("\nEscolha uma opção [1]: ").strip() or "1"

    if opcao == "1":
        dados = gerar_base_simulada()
        executar_analise_base(dados, percentil_alto_valor=80.0)
    elif opcao == "2":
        print("\nDefina os parâmetros (Enter para manter o padrão):")
        n_usuarios = ler_int("Número de usuários", 500, minimo=10)
        semente = ler_int("Semente aleatória", 42, minimo=0)
        prob_compra = ler_float("Probabilidade de compra (0 a 1, para quem tem itens)", 0.65)
        prob_compra = min(max(prob_compra, 0.01), 1.0)
        peso_visita = ler_float("Peso de cada visita no valor da compra (R$)", 12.0)
        peso_item = ler_float("Peso de cada item no valor da compra (R$)", 45.0)
        percentil = ler_float("Percentil de corte para Alto Valor (ex.: 80 = top 20%)", 80.0)
        percentil = min(max(percentil, 50.0), 99.0)

        dados = gerar_base_simulada(
            n_usuarios=n_usuarios,
            semente=semente,
            prob_compra=prob_compra,
            peso_visita=peso_visita,
            peso_item=peso_item,
        )
        executar_analise_base(dados, percentil_alto_valor=percentil)
    elif opcao == "3":
        calculadora_metricas_manual()
    elif opcao == "0":
        print("Encerrado.")
    else:
        print("Opção inválida.")


if __name__ == "__main__":
    main()
