# Laboratório E-commerce, CRM & Marketing (NumPy + CLI + Web Offline)

Projeto prático de evolução gradual em **NumPy**, **análise de métricas de marketing**, **CRM comportamental** e **engenharia de ferramentas locais** (CLI no PowerShell/CMD e aplicação web autossuficiente em HTML/CSS/JS).

O objetivo deste repositório vai além do roteiro inicial de laboratório: mostrar como transformar conceitos numéricos (arrays, máscaras booleanas, broadcasting, correlação de Pearson e divisão segura) em ferramentas úteis para tomada de decisão, com validação de dados e rastreabilidade via CSV.

---

## Sumário

1. [Arquitetura e Evolução do Projeto](#arquitetura-e-evolução-do-projeto)
2. [Aprendizados Técnicos de NumPy (na Prática)](#aprendizados-técnicos-de-numpy-na-prática)
3. [Regras de Negócio, Métricas e Casos de Borda](#regras-de-negócio-métricas-e-casos-de-borda)
4. [Aplicação Web Offline (`analise_ecommerce_crm_web-v4.html`)](#aplicação-web-offline-analise_ecommerce_crm_web-v4html)
5. [CLI Interativa (`analise_ecommerce_crm_v4.py`)](#cli-interativa-analise_ecommerce_crm_v4py)
6. [Fluxo de Testes e Validação](#fluxo-de-testes-e-validação)
7. [Estrutura Sugerida do Repositório](#estrutura-sugerida-do-repositório)
8. [Próximos Passos de Portfólio](#próximos-passos-de-portfólio)

---

## Arquitetura e Evolução do Projeto

O projeto foi construído em camadas para evitar que o código ficasse preso a um script descartável:

| Camada | Artefato | Papel no projeto |
| :--- | :--- | :--- |
| **Laboratório base** | `laboratorio_numpy_marketing.py` | Exploração de `ndarray`, funções reaproveitáveis, eixos, broadcasting, produto matricial (`@`) e benchmarks por canal. |
| **CLI evolutiva** | `analise_ecommerce_crm_v3.py` → `analise_ecommerce_crm_v4.py` | Simulação determinística, segmentação, correlação com exportação de PNG, calculadora manual com alertas e exportação incremental para CSV. |
| **Interface Web** | `analise_ecommerce_crm_web-v4.html` | Dashboard 100% offline com calculadora livre, funil proporcional, recomendações dinâmicas, histórico editável, importação/exportação CSV e heatmaps em SVG. |

### Decisão de design: separar mídia agregada de CRM comportamental

Uma lição importante de modelagem de dados aplicada aqui foi **não misturar estatística de base com métricas de campanha**:

* **Calculadora de Campanha Real (agregada):** trabalha com 1 registro por campanha (`impressões`, `cliques`, `conversões`, `custo`, `receita`). Não faz sentido calcular matriz de Pearson individual sobre um único agregado.
* **Simulação & CRM (comportamental):** trabalha com $N$ registros por usuário (`visitas`, `minutos`, `itens`, `compra`), permitindo percentis (ex.: $P_{80}$), segmentação e correlação linear.
* **Ponte conceitual:** a calculadora pode enviar a `CVR` como referência inicial para a simulação, mantendo explícito que se trata de uma ponte conceitual e não de recalcular correlação sobre totais.

---

## Aprendizados Técnicos de NumPy (na Prática)

### 1. Anatomia, reprodutibilidade e `default_rng`
Em simulações de CRM, reprodutibilidade é obrigatória para comparar mudanças de regra sem ruído aleatório. O uso de gerador com semente fixa (`np.random.default_rng(semente)`) garante execuções determinísticas.

### 2. Eixos (`axis=0`) e estatística descritiva
Em matrizes onde linhas são usuários e colunas são variáveis (`visitas`, `minutos`, `itens`, `compra`), operações ao longo de `axis=0` calculam médias e medianas por feature sem laços explícitos em Python.

### 3. Máscaras booleanas e segmentação sem mutação destrutiva
Em vez de filtrar listas manualmente, máscaras booleanas isolam subconjuntos relevantes:

* **Compradores:** `compra > 0` (evita distorcer ticket médio com zeros).
* **Alto valor:** percentil $P_k$ calculado apenas sobre compradores (`compra >= corte_alto_valor`).
* **Engajados sem compra:** `compra == 0` combinado com engajamento acima da mediana (`visitas` ou `minutos`) e `itens > 0`.

### 4. Correlação de Pearson (`np.corrcoef`)
A matriz de correlação ajuda a identificar alavancas associadas ao valor de compra, tanto na base completa quanto apenas entre compradores (onde a ausência de zeros muda a leitura do relacionamento entre variáveis).

### 5. Invariantes numéricos
Antes de calcular métricas ou gerar gráficos, validar finitude (`np.isfinite`) e tratar denominadores nulos evita `NaN` silencioso e `ZeroDivisionError`.

---

## Regras de Negócio, Métricas e Casos de Borda

Todas as taxas e custos seguem divisão segura (retornando `0` quando o denominador é zero, exceto retorno sobre investimento quando não há custo):

* **CTR (%):** $(\text{Cliques} / \text{Impressões}) \times 100$
* **CVR (%):** $(\text{Conversões} / \text{Cliques}) \times 100$
* **CPC:** $\text{Custo} / \text{Cliques}$
* **CPM:** $(\text{Custo} / \text{Impressões}) \times 1000$
* **CPA:** $\text{Custo} / \text{Conversões}$
* **Ticket médio:** $\text{Receita} / \text{Conversões}$
* **ROAS:** $\text{Receita} / \text{Custo}$ — **`N/A (custo 0)`** quando $\text{Custo} = 0$
* **ROI (%):** $((\text{Receita} - \text{Custo}) / \text{Custo}) \times 100$ — **`N/A (custo 0)`** quando $\text{Custo} = 0$

### Alertas automáticos de consistência de funil
* Cliques maiores que Impressões ($\text{CTR} > 100\%$)
* Conversões maiores que Cliques ($\text{CVR} > 100\%$)
* Cliques com Impressões igual a zero
* Conversões com Cliques igual a zero
* Rejeição de valores negativos e aceitação de vírgula ou ponto decimal na entrada

---

## Aplicação Web Offline (`analise_ecommerce_crm_web-v4.html`)

Arquivo único sem dependências externas (funciona abrindo direto no navegador):

* **Calculadora de Campanha Real:** entradas livres, confirmação visual de cálculo, 8 KPI cards, funil visual proporcional e plano de ação dinâmico (Mídia/Criativo, Conversão/LP, Financeiro/Margem e Integridade).
* **Histórico de Comparação:** suporte a **Rever / Editar**, **Atualizar na Comparação**, **Salvar como Nova** e **Excluir**, com destaque visual da linha em edição.
* **CSV no navegador:** **Exportar CSV** (com UTF-8 BOM para compatibilidade com Excel) e **Importar CSV** para recarregar campanhas.
* **Simulação & CRM:** controles de usuários, semente, probabilidade de compra e percentil, tabela de segmentação, **heatmaps em SVG** (sem sobreposição de rótulos), tema claro/escuro e exportação de resumo em CSV.

---

## CLI Interativa (`analise_ecommerce_crm_v4.py`)

```powershell
python analise_ecommerce_crm_v4.py
```

* **Opção 1:** análise completa com base simulada padrão (500 usuários, semente `42`).
* **Opção 2:** simulação personalizada + exportação opcional de `resumo_simulacao_crm.csv` e `correlacao_ecommerce.png`.
* **Opção 3:** calculadora manual com alertas de funil e append incremental em `historico_campanhas.csv`.

---

## Fluxo de Testes e Validação

Cenários recomendados para validar paridade entre CLI e Web:

1. **Campanha saudável:** `250000` | `10000` | `500` | `15000` | `90000` (`ROAS 6.00x`, `ROI 500.00%`).
2. **Prejuízo / baixa conversão:** `500000` | `2500` | `10` | `12000` | `1500` (`ROAS 0.12x`, `ROI -87.50%`).
3. **Custo zero (orgânico/cupom):** `30000` | `1500` | `60` | `0` | `9000` (`ROAS` e `ROI` em `N/A (custo 0)`).
4. **Sem cliques / sem conversões:** valida zeros sem quebrar formatação.
5. **Inconsistência de funil:** `1000` | `2500` | `100` | `500` | `2000` (dispara alerta de `Cliques > Impressões`).
6. **Entrada inválida / decimal:** testa vírgula (`12,5`), negativos (bloqueio) e texto (tratamento seguro).

---

## Estrutura Sugerida do Repositório

```text
.
├── README.md
├── laboratorio_numpy_marketing.py
├── analise_ecommerce_crm_v3.py
├── analise_ecommerce_crm_v4.py
├── analise_ecommerce_crm_web-v4.html
└── exemplos/
    └── campanhas_teste.csv
```

---

## Próximos Passos de Portfólio

* Consolidar múltiplos arquivos `historico_campanhas_*.csv` com comparação temporal (mês a mês / safra).
* Adicionar testes automatizados (`pytest`) para as funções puras de métricas, validação e parsing de CSV.
* Incluir capturas de tela da interface web (temas claro e escuro) e do heatmap gerado pelo CLI no `README.md`.