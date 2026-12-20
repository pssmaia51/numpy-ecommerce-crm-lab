# -*- coding: utf-8 -*-
"""
Laboratório NumPy — Foco em Métricas de Marketing
Projetado para execução direta no PowerShell / terminal Windows.

Execução:
    python laboratorio_numpy_marketing.py
Se necessário para acentos no console antigo do Windows:
    $env:PYTHONUTF8 = "1"; python laboratorio_numpy_marketing.py
"""

import sys
import time
import numpy as np

# Garante saída UTF-8 no console do Windows quando suportado
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def cabecalho(titulo: str) -> None:
    print("\n" + "=" * 68)
    print(f" {titulo}")
    print("=" * 68)


# ---------------------------------------------------------------------------
# 1. Verificação do ambiente e anatomia do ndarray
# ---------------------------------------------------------------------------
def bloco_anatomia() -> None:
    cabecalho("1. AMBIENTE E ANATOMIA DO NDARRAY (DADOS DE CAMPANHA)")
    print(f"Python: {sys.version.split()[0]} | NumPy: {np.__version__}")

    canais = ["Busca", "Social", "Display", "E-mail"]
    # Matriz 3 campanhas x 4 canais (impressões diárias médias)
    impressoes = np.array([
        [120_000, 95_000, 180_000, 40_000],  # Campanha A - Lançamento
        [85_000, 110_000, 90_000, 55_000],   # Campanha B - Remarketing
        [150_000, 130_000, 210_000, 62_000], # Campanha C - Sazonal
    ], dtype=np.int64)

    print("Canais:", canais)
    print("Impressões (linhas = campanhas, colunas = canais):")
    print(impressoes)
    print(f"ndim: {impressoes.ndim} | shape: {impressoes.shape} | size: {impressoes.size} | dtype: {impressoes.dtype}")


# ---------------------------------------------------------------------------
# 2. Funções flexíveis de métricas de marketing (reaproveitáveis)
# ---------------------------------------------------------------------------
def calcular_metricas(
    impressoes: np.ndarray,
    cliques: np.ndarray,
    conversoes: np.ndarray,
    custo: np.ndarray,
    receita: np.ndarray,
) -> dict[str, np.ndarray]:
    """Calcula KPIs de marketing com proteção contra divisão por zero."""
    imp = np.asarray(impressoes, dtype=np.float64)
    cli = np.asarray(cliques, dtype=np.float64)
    con = np.asarray(conversoes, dtype=np.float64)
    cus = np.asarray(custo, dtype=np.float64)
    rec = np.asarray(receita, dtype=np.float64)

    def div_segura(num: np.ndarray, den: np.ndarray) -> np.ndarray:
        return np.divide(num, den, out=np.zeros_like(num, dtype=np.float64), where=den != 0)

    ctr = div_segura(cli, imp) * 100.0        # (%)
    cvr = div_segura(con, cli) * 100.0        # Taxa de conversão (%)
    cpc = div_segura(cus, cli)                # R$ por clique
    cpm = div_segura(cus, imp) * 1000.0       # R$ por mil impressões
    cpa = div_segura(cus, con)                # R$ por conversão
    roas = div_segura(rec, cus)               # Retorno sobre investimento em mídia
    roi = div_segura(rec - cus, cus) * 100.0  # (%)

    return {
        "CTR (%)": ctr,
        "CVR (%)": cvr,
        "CPC (R$)": cpc,
        "CPM (R$)": cpm,
        "CPA (R$)": cpa,
        "ROAS (x)": roas,
        "ROI (%)": roi,
    }


def bloco_metricas_marketing() -> None:
    cabecalho("2. CÁLCULO VETORIZADO DE MÉTRICAS (REAPROVEITÁVEL)")
    canais = ["Busca", "Social", "Display", "E-mail"]

    # Exemplo realístico por canal
    impressoes = np.array([120_000, 95_000, 180_000, 40_000])
    cliques    = np.array([4_800,   2_850,  1_440,   2_400])
    conversoes = np.array([240,     114,    36,      180])
    custo      = np.array([7_200,   4_275,  2_160,   600], dtype=np.float64)
    receita    = np.array([38_400,  17_100, 5_040,   21_600], dtype=np.float64)

    metricas = calcular_metricas(impressoes, cliques, conversoes, custo, receita)

    cab = f"{'Métrica':<12}" + "".join(f"{c:>12}" for c in canais)
    print(cab)
    print("-" * len(cab))
    for nome, valores in metricas.items():
        linha = f"{nome:<12}" + "".join(f"{v:>12.2f}" for v in valores)
        print(linha)


# ---------------------------------------------------------------------------
# 3. Eixos (axis) e broadcasting aplicados a campanhas
# ---------------------------------------------------------------------------
def bloco_eixos_broadcasting() -> None:
    cabecalho("3. EIXOS (axis) E BROADCASTING NA OTIMIZAÇÃO DE VERBA")
    # 3 campanhas x 4 canais (verba planejada em R$)
    verba = np.array([
        [5_000, 3_500, 2_000, 500],
        [4_000, 4_500, 1_500, 700],
        [6_500, 5_000, 3_000, 800],
    ], dtype=np.float64)

    # Multiplicador de ajuste por canal (broadcasting ao longo das linhas)
    ajuste_canal = np.array([1.15, 1.00, 0.85, 1.25])
    verba_ajustada = verba * ajuste_canal

    print("Total planejado por canal (axis=0):   ", verba.sum(axis=0))
    print("Total planejado por campanha (axis=1):", verba.sum(axis=1))
    print("Ajuste aplicado por canal:            ", ajuste_canal)
    print("Nova verba por campanha (axis=1):     ", verba_ajustada.sum(axis=1))

    # Participação (%) de cada canal dentro de cada campanha
    totais_campanha = verba_ajustada.sum(axis=1, keepdims=True)
    participacao_pct = (verba_ajustada / totais_campanha) * 100.0
    print("\nParticipação (%) por canal em cada campanha:")
    print(np.round(participacao_pct, 1))


# ---------------------------------------------------------------------------
# 4. Produto matricial (@) para estimativa de receita por canal/peso
# ---------------------------------------------------------------------------
def bloco_produto_matricial() -> None:
    cabecalho("4. PRODUTO MATRICIAL (@) — PREVISÃO DE CONVERSÕES E RECEITA")
    # Investimento por campanha x canal (em milhares de R$)
    investimento_mil = np.array([
        [5.0, 3.5, 2.0, 0.5],
        [4.0, 4.5, 1.5, 0.7],
        [6.5, 5.0, 3.0, 0.8],
    ])

    # Conversões estimadas por R$ 1.000 investidos em cada canal
    conv_por_mil = np.array([33.0, 26.5, 16.5, 120.0])
    ticket_medio = 155.0

    conversoes_est = investimento_mil @ conv_por_mil
    receita_est = conversoes_est * ticket_medio

    for i, (conv, rec) in enumerate(zip(conversoes_est, receita_est), start=1):
        print(f"Campanha {i}: {conv:6.1f} conversões estimadas | Receita est.: R$ {rec:10,.2f}")


# ---------------------------------------------------------------------------
# 5. Benchmark rápido: Python puro vs NumPy (cálculo de CTR em lote)
# ---------------------------------------------------------------------------
def bloco_benchmark(n: int = 1_000_000) -> None:
    cabecalho(f"5. BENCHMARK DE CTR ({n:,} REGISTROS): PYTHON PURO vs NUMPY")
    rng = np.random.default_rng(42)
    impressoes_np = rng.integers(100, 10_000, size=n, dtype=np.int64)
    cliques_np = rng.integers(0, 100, size=n, dtype=np.int64)

    # Converte para listas nativas (float/int puros) para comparação justa
    impressoes_py = impressoes_np.tolist()
    cliques_py = cliques_np.tolist()

    t0 = time.perf_counter()
    ctr_py = [(c / i) * 100.0 for c, i in zip(cliques_py, impressoes_py)]
    t_py = time.perf_counter() - t0

    t0 = time.perf_counter()
    ctr_np = (cliques_np / impressoes_np) * 100.0
    t_np = time.perf_counter() - t0

    ganho = t_py / t_np if t_np > 0 else float("inf")
    print(f"Python puro: {t_py:.4f} s (amostra CTR[0] = {ctr_py[0]:.4f}%)")
    print(f"NumPy:       {t_np:.4f} s (amostra CTR[0] = {ctr_np[0]:.4f}%)")
    print(f"Aceleração aproximada: {ganho:.1f}x mais rápido com NumPy")


def main() -> None:
    bloco_anatomia()
    bloco_metricas_marketing()
    bloco_eixos_broadcasting()
    bloco_produto_matricial()
    bloco_benchmark(n=1_000_000)
    print("\nLaboratório concluído com sucesso.")


if __name__ == "__main__":
    main()
