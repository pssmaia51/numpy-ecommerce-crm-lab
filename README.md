# 📊 Laboratório E-commerce, CRM & Marketing

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Análise%20Numérica-013243?logo=numpy&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-Interface%20Web-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-Estilização-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Interatividade-F7DF1E?logo=javascript&logoColor=black)
![CSV](https://img.shields.io/badge/CSV-Persistência-green)
![Status](https://img.shields.io/badge/Status-Em%20Desenvolvimento-orange)
![Offline](https://img.shields.io/badge/Funcionamento-100%25%20Offline-success)

> Projeto prático de evolução gradual em **NumPy, análise de métricas de marketing, CRM comportamental e engenharia de ferramentas locais**, utilizando CLI interativa no PowerShell/CMD e aplicação web autossuficiente em HTML, CSS e JavaScript.

---

## 📑 Sumário

- [Sobre o Projeto](#-sobre-o-projeto)
- [Objetivos](#-objetivos)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Arquitetura e Evolução](#-arquitetura-e-evolução)
- [Modelagem de Dados](#-modelagem-de-dados)
- [Aprendizados de NumPy](#-aprendizados-de-numpy)
- [Métricas de Marketing](#-métricas-de-marketing)
- [Segmentação de CRM](#-segmentação-de-crm)
- [Validação e Regras de Negócio](#-validação-e-regras-de-negócio)
- [Aplicação Web Offline](#-aplicação-web-offline)
- [CLI Interativa](#-cli-interativa)
- [Instalação e Execução](#-instalação-e-execução)
- [Testes e Validação](#-testes-e-validação)
- [Estrutura do Repositório](#-estrutura-do-repositório)
- [Roadmap](#-roadmap)
- [Considerações Finais](#-considerações-finais)

---

## 🎯 Sobre o Projeto

O projeto foi desenvolvido como uma evolução de um laboratório de análise de dados com NumPy, ampliando o escopo inicial para uma solução prática de análise de campanhas de marketing, comportamento de clientes e desempenho comercial de e-commerce.

O objetivo é demonstrar como conceitos matemáticos, estatísticos e computacionais podem ser transformados em ferramentas úteis para a tomada de decisão.

A solução contempla:

- Análise numérica com NumPy.
- Simulação de comportamento de usuários.
- Segmentação de clientes.
- Análise de campanhas de marketing.
- Cálculo de indicadores de desempenho (KPIs).
- Correlação estatística entre variáveis.
- Visualização de dados.
- Validação de entradas e regras de negócio.
- Persistência e exportação de dados via CSV.
- Interface interativa via terminal.
- Aplicação web offline e independente de servidores.

---

## 🚀 Objetivos

### Objetivo geral

Desenvolver uma solução integrada de análise de dados aplicada ao contexto de e-commerce, CRM e marketing digital, utilizando ferramentas de processamento numérico, estatística e desenvolvimento de software.

### Objetivos específicos

- Aplicar conceitos de álgebra linear e estatística utilizando NumPy.
- Desenvolver funções reutilizáveis e modularizadas.
- Implementar mecanismos de validação e tratamento de exceções.
- Calcular indicadores de desempenho de campanhas.
- Identificar padrões de comportamento dos consumidores.
- Implementar segmentação de clientes por critérios estatísticos.
- Garantir a reprodutibilidade das simulações.
- Desenvolver interfaces acessíveis via terminal e navegador.
- Manter histórico de campanhas com rastreabilidade via CSV.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Processamento de dados e regras de negócio |
| NumPy | Computação numérica e estatística |
| Matplotlib | Geração de gráficos e matrizes de correlação |
| HTML5 | Estrutura da aplicação web |
| CSS3 | Estilização e temas visuais |
| JavaScript | Interatividade e processamento no navegador |
| SVG | Renderização de heatmaps |
| CSV | Persistência e intercâmbio de dados |
| PowerShell | Execução da aplicação CLI |
| CMD | Execução alternativa da aplicação CLI |
| Git e GitHub | Versionamento e documentação |

---

## 🏗️ Arquitetura e Evolução do Projeto

O projeto foi construído em camadas para evitar que o código permanecesse limitado a um script descartável, favorecendo a reutilização, a manutenção e a evolução gradual das funcionalidades.

### Evolução dos artefatos

| Camada | Artefato | Responsabilidade |
|---|---|---|
| Laboratório Base | `laboratorio_numpy_marketing.py` | Exploração de arrays, eixos, broadcasting e operações matriciais. |
| CLI V3 | `analise_ecommerce_crm_v3.py` | Evolução inicial das análises e regras de negócio. |
| CLI V4 | `analise_ecommerce_crm_v4.py` | Simulação, segmentação, correlação, calculadora e histórico CSV. |
| Interface Web | `analise_ecommerce_crm_web-v4.html` | Dashboard offline, calculadora, CRM, histórico e visualizações. |

### Visão conceitual da arquitetura

```mermaid
flowchart TD
    A["Laboratório NumPy"] --> B["Processamento Numérico"]
    B --> C["Métricas de Marketing"]
    B --> D["CRM Comportamental"]

    C --> E["CLI Interativa"]
    D --> E

    C --> F["Aplicação Web Offline"]
    D --> F

    E --> G["Histórico CSV"]
    F --> G

    D --> H["Correlação de Pearson"]
    H --> I["Heatmap e Visualização"]

    G --> J["Análise e Tomada de Decisão"]
    I --> J
```

### Princípios de desenvolvimento

- Separação de responsabilidades.
- Reutilização de funções.
- Validação de dados.
- Reprodutibilidade.
- Independência de serviços externos.
- Rastreabilidade das informações.
- Evolução incremental.
- Simplicidade e facilidade de manutenção.

---

## 🧠 Modelagem de Dados

### Decisão de design: separar mídia agregada de CRM comportamental

Uma das principais decisões de modelagem foi separar as métricas agregadas de campanhas dos dados individuais de comportamento dos usuários.

### 1. Calculadora de Campanha Real

Trabalha com um registro agregado por campanha.

| Campo | Tipo | Descrição |
|---|---|---|
| Impressões | Inteiro | Quantidade de exibições |
| Cliques | Inteiro | Quantidade de cliques |
| Conversões | Inteiro | Quantidade de conversões |
| Custo | Decimal | Investimento realizado |
| Receita | Decimal | Receita gerada |

Esses dados permitem calcular indicadores de desempenho, mas não são suficientes para produzir uma matriz de correlação individual entre usuários.

### 2. Simulação e CRM Comportamental

Trabalha com N registros individuais, permitindo análises estatísticas mais detalhadas.

| Variável | Tipo | Descrição |
|---|---|---|
| Visitas | Inteiro | Quantidade de visitas do usuário |
| Minutos | Float | Tempo de permanência |
| Itens | Inteiro | Quantidade de itens de interesse |
| Compra | Float | Valor de compra do usuário |

Essa estrutura permite:

- Análise de médias e medianas.
- Cálculo de percentis.
- Segmentação de consumidores.
- Identificação de usuários engajados.
- Identificação de clientes de alto valor.
- Correlação entre variáveis.

### 3. Ponte conceitual entre campanha e CRM

A calculadora de campanhas pode fornecer a taxa de conversão (CVR) como referência inicial para a simulação comportamental.

Essa integração é conceitual e não representa o cálculo de correlação sobre dados agregados.

---

## 🔬 Aprendizados de NumPy

### 1. Arrays multidimensionais

Utilização de `ndarray` para representar usuários e suas respectivas características comportamentais.

```python
import numpy as np

usuarios = np.array([
    [5, 25, 3, 150],
    [2, 10, 1, 0],
    [8, 40, 5, 450],
    [3, 15, 2, 0]
])

print(usuarios.shape)
```

Estrutura da matriz:

- Linhas: usuários.
- Colunas: variáveis comportamentais.

### 2. Reprodutibilidade com `default_rng`

Em simulações de CRM, a reprodutibilidade é fundamental para comparar mudanças de regras sem interferência de novas distribuições aleatórias.

```python
import numpy as np

rng = np.random.default_rng(42)
```

A utilização de uma semente fixa permite reproduzir os mesmos resultados sob as mesmas condições de execução.

### 3. Eixos (`axis`)

Operações ao longo do eixo zero permitem calcular estatísticas por variável.

```python
medias = np.mean(usuarios, axis=0)

medianas = np.median(usuarios, axis=0)
```

### 4. Máscaras booleanas

As máscaras booleanas permitem selecionar subconjuntos de dados sem a necessidade de percorrer manualmente todos os registros.

```python
compradores = usuarios[usuarios[:, 3] > 0]
```

Aplicações:

- Identificação de compradores.
- Segmentação por valor de compra.
- Identificação de usuários sem conversão.
- Análise de engajamento.

### 5. Percentis

Utilização de percentis para estabelecer critérios de segmentação.

```python
corte_alto_valor = np.percentile(
    compradores[:, 3],
    80
)
```

O percentil 80 pode ser utilizado como referência para identificar compradores com valores de compra mais elevados.

### 6. Broadcasting

Aplicação de operações entre arrays com dimensões compatíveis, reduzindo a necessidade de laços explícitos.

### 7. Produto matricial

Exploração de operações matriciais utilizando o operador `@`.

```python
resultado = matriz_a @ matriz_b
```

### 8. Correlação de Pearson

A matriz de correlação permite identificar associações lineares entre as variáveis analisadas.

```python
correlacao = np.corrcoef(
    usuarios,
    rowvar=False
)
```

A análise pode ser realizada sobre:

- Base completa de usuários.
- Apenas usuários compradores.

Essa separação é importante porque a presença de valores zero pode influenciar a interpretação das correlações.

> Correlação não implica causalidade. Os resultados devem ser interpretados dentro do contexto da análise.

### 9. Invariantes numéricos

Validação de valores antes do processamento:

```python
np.isfinite(dados)
```

Objetivos:

- Evitar valores `NaN`.
- Identificar valores infinitos.
- Evitar divisões inválidas.
- Garantir consistência estatística.
- Proteger a geração de gráficos.

---

## 📈 Métricas de Marketing

As métricas são calculadas utilizando mecanismos de divisão segura.

Quando o denominador é zero, as métricas operacionais retornam zero. Para ROAS e ROI, a ausência de custo resulta em `N/A (custo 0)`.

### CTR — Click Through Rate

Taxa de cliques sobre as impressões.

$$
CTR = \frac{Cliques}{Impressões} \times 100
$$

### CVR — Conversion Rate

Taxa de conversão sobre os cliques.

$$
CVR = \frac{Conversões}{Cliques} \times 100
$$

### CPC — Cost Per Click

Custo médio por clique.

$$
CPC = \frac{Custo}{Cliques}
$$

### CPM — Cost Per Mille

Custo por mil impressões.

$$
CPM = \frac{Custo}{Impressões} \times 1000
$$

### CPA — Cost Per Acquisition

Custo por aquisição ou conversão.

$$
CPA = \frac{Custo}{Conversões}
$$

### Ticket Médio

Receita média por conversão.

$$
Ticket = \frac{Receita}{Conversões}
$$

### ROAS — Return on Ad Spend

Retorno sobre o investimento em publicidade.

$$
ROAS = \frac{Receita}{Custo}
$$

### ROI — Return on Investment

Retorno sobre o investimento considerado no cálculo.

$$
ROI = \frac{Receita - Custo}{Custo} \times 100
$$

> O ROI apresentado considera os custos informados na calculadora. Caso outros custos operacionais não estejam incluídos, o indicador não representa necessariamente a lucratividade líquida do negócio.

### Resumo dos indicadores

| Indicador | Descrição | Unidade |
|---|---|---|
| CTR | Taxa de cliques | % |
| CVR | Taxa de conversão | % |
| CPC | Custo por clique | R$ |
| CPM | Custo por mil impressões | R$ |
| CPA | Custo por aquisição | R$ |
| Ticket Médio | Receita média por conversão | R$ |
| ROAS | Retorno sobre publicidade | Multiplicador |
| ROI | Retorno sobre investimento | % |

---

## 👥 Segmentação de CRM

A segmentação comportamental utiliza critérios estatísticos e regras de negócio para identificar diferentes perfis de consumidores.

### Compradores

Usuários que realizaram compras.

```python
compra > 0
```

### Clientes de Alto Valor

Compradores cujo valor de compra é igual ou superior ao percentil definido.

```python
compra >= corte_alto_valor
```

O percentil é calculado exclusivamente sobre a população de compradores.

### Engajados sem Compra

Usuários que demonstraram interesse, mas não realizaram conversão.

Critérios:

- Compra igual a zero.
- Visitas ou minutos acima da mediana.
- Quantidade de itens superior a zero.

### Aplicações estratégicas

| Segmento | Possível ação |
|---|---|
| Compradores | Fidelização e relacionamento |
| Alto Valor | Programas de benefícios e retenção |
| Engajados sem Compra | Remarketing e recuperação de interesse |
| Não Compradores | Análise de comportamento e oportunidades de conversão |

---

## ⚙️ Validação e Regras de Negócio

O sistema implementa mecanismos de consistência para evitar resultados inválidos ou interpretações equivocadas.

### Alertas automáticos de funil

- Cliques maiores que impressões.
- Conversões maiores que cliques.
- Cliques com impressões iguais a zero.
- Conversões com cliques iguais a zero.

### Tratamento de entradas

- Rejeição de valores negativos.
- Aceitação de vírgula decimal.
- Aceitação de ponto decimal.
- Tratamento de entradas textuais inválidas.
- Divisão segura.
- Validação de finitude numérica.
- Tratamento de campanhas com custo zero.

### Casos de borda

| Situação | Comportamento esperado |
|---|---|
| Impressões iguais a zero | Divisão segura |
| Cliques iguais a zero | Divisão segura |
| Conversões iguais a zero | Divisão segura |
| Custo igual a zero | ROAS e ROI como N/A |
| Valores negativos | Entrada rejeitada |
| Cliques superiores às impressões | Alerta de inconsistência |
| Conversões superiores aos cliques | Alerta de inconsistência |

---

## 🌐 Aplicação Web Offline

**Arquivo:** `analise_ecommerce_crm_web-v4.html`

A aplicação web foi desenvolvida em um único arquivo HTML, incorporando CSS e JavaScript, sem dependências externas.

Pode ser executada diretamente no navegador, sem necessidade de servidor ou conexão com a internet.

### Funcionalidades

#### Calculadora de Campanha Real

- Entradas personalizadas.
- Confirmação visual do cálculo.
- Oito cards de indicadores.
- Funil visual proporcional.
- Alertas automáticos.
- Plano de ação dinâmico.

#### Plano de ação

As recomendações são organizadas em quatro dimensões:

- Mídia e Criativo.
- Conversão e Landing Page.
- Financeiro e Margem.
- Integridade dos Dados.

#### Histórico de Comparação

- Rever campanha.
- Editar campanha.
- Atualizar na comparação.
- Salvar como nova campanha.
- Excluir campanha.
- Destaque visual da linha em edição.

#### Importação e Exportação CSV

- Exportação de campanhas.
- Importação de históricos.
- Codificação UTF-8 com BOM.
- Compatibilidade com Excel.
- Exportação de resumos de simulação.

#### Simulação e CRM

- Controle da quantidade de usuários.
- Controle de semente aleatória.
- Controle da probabilidade de compra.
- Configuração de percentil.
- Tabela de segmentação.
- Matriz de correlação.
- Heatmaps em SVG.
- Temas claro e escuro.

### Características técnicas

- 100% offline.
- Sem servidor backend.
- Sem banco de dados externo.
- Sem bibliotecas JavaScript externas.
- Arquivo único.
- Processamento local no navegador.

---

## 💻 CLI Interativa

**Arquivo:** `analise_ecommerce_crm_v4.py`

A interface de linha de comando permite executar as análises diretamente pelo terminal.

### Execução

```powershell
python analise_ecommerce_crm_v4.py
```

### Menu de funcionalidades

#### Opção 1 — Análise completa

- Base simulada padrão.
- 500 usuários.
- Semente 42.
- Estatística descritiva.
- Segmentação comportamental.
- Correlação de variáveis.

#### Opção 2 — Simulação personalizada

- Quantidade personalizada de usuários.
- Configuração de parâmetros.
- Análise estatística.
- Segmentação de CRM.
- Exportação opcional de resultados.

Arquivos gerados:

```text
resumo_simulacao_crm.csv
correlacao_ecommerce.png
```

#### Opção 3 — Calculadora manual

- Entrada de dados de campanhas.
- Cálculo de KPIs.
- Alertas de consistência.
- Histórico incremental.

Arquivo gerado:

```text
historico_campanhas.csv
```

---

## 📦 Instalação e Execução

### Pré-requisitos

- Python 3.
- NumPy.
- Matplotlib.
- Navegador web moderno.
- Git (opcional).

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Acessar o diretório

```bash
cd nome-do-repositorio
```

### 3. Criar ambiente virtual

No PowerShell:

```powershell
python -m venv .venv
```

### 4. Ativar o ambiente virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```powershell
pip install numpy matplotlib
```

### 6. Executar o laboratório base

```powershell
python laboratorio_numpy_marketing.py
```

### 7. Executar a CLI

```powershell
python analise_ecommerce_crm_v4.py
```

### 8. Executar a aplicação web

Abra o arquivo abaixo diretamente no navegador:

```text
analise_ecommerce_crm_web-v4.html
```

Não é necessário instalar dependências para utilizar a aplicação web.

---

## 🧪 Testes e Validação

Os seguintes cenários são recomendados para validar a paridade dos resultados entre a CLI e a aplicação web.

### Cenário 1 — Campanha saudável

| Indicador de entrada | Valor |
|---|---:|
| Impressões | 250.000 |
| Cliques | 10.000 |
| Conversões | 500 |
| Custo | R$ 15.000,00 |
| Receita | R$ 90.000,00 |

**Resultados esperados:**

| KPI | Resultado |
|---|---:|
| CTR | 4,00% |
| CVR | 5,00% |
| CPC | R$ 1,50 |
| CPM | R$ 60,00 |
| CPA | R$ 30,00 |
| Ticket Médio | R$ 180,00 |
| ROAS | 6,00x |
| ROI | 500,00% |

### Cenário 2 — Prejuízo e baixa conversão

| Indicador de entrada | Valor |
|---|---:|
| Impressões | 500.000 |
| Cliques | 2.500 |
| Conversões | 10 |
| Custo | R$ 12.000,00 |
| Receita | R$ 1.500,00 |

**Resultados esperados:**

| KPI | Resultado |
|---|---:|
| CTR | 0,50% |
| CVR | 0,40% |
| CPC | R$ 4,80 |
| CPM | R$ 24,00 |
| CPA | R$ 1.200,00 |
| Ticket Médio | R$ 150,00 |
| ROAS | 0,13x |
| ROI | -87,50% |

### Cenário 3 — Custo zero

| Indicador de entrada | Valor |
|---|---:|
| Impressões | 30.000 |
| Cliques | 1.500 |
| Conversões | 60 |
| Custo | R$ 0,00 |
| Receita | R$ 9.000,00 |

**Resultados esperados:**

- ROAS: `N/A (custo 0)`
- ROI: `N/A (custo 0)`
- Demais indicadores calculados normalmente.

### Cenário 4 — Sem cliques e sem conversões

Validar:

- Divisão segura.
- Formatação dos indicadores.
- Ausência de erros de execução.

### Cenário 5 — Inconsistência de funil

| Indicador de entrada | Valor |
|---|---:|
| Impressões | 1.000 |
| Cliques | 2.500 |
| Conversões | 100 |
| Custo | R$ 500,00 |
| Receita | R$ 2.000,00 |

**Resultado esperado:**

```text
ALERTA: Cliques maiores que Impressões.
```

### Cenário 6 — Entradas inválidas

Validar o comportamento para:

- Valores negativos.
- Entradas textuais.
- Campos vazios.
- Valores decimais com vírgula.
- Valores decimais com ponto.

---

## 📂 Estrutura do Repositório

```text
.
├── README.md
├── laboratorio_numpy_marketing.py
├── analise_ecommerce_crm_v3.py
├── analise_ecommerce_crm_v4.py
├── analise_ecommerce_crm_web-v4.html
│
└── exemplos/
    └── campanhas_teste.csv
```

### Descrição dos arquivos

| Arquivo | Descrição |
|---|---|
| `README.md` | Documentação principal |
| `laboratorio_numpy_marketing.py` | Laboratório de computação numérica |
| `analise_ecommerce_crm_v3.py` | Versão anterior da CLI |
| `analise_ecommerce_crm_v4.py` | Versão evolutiva da CLI |
| `analise_ecommerce_crm_web-v4.html` | Aplicação web offline |
| `campanhas_teste.csv` | Base de campanhas para validação |

### Arquivos gerados durante a execução

```text
historico_campanhas.csv
resumo_simulacao_crm.csv
correlacao_ecommerce.png
```

---

## 🗺️ Roadmap

### Etapa 1 — Fundamentos NumPy

- [x] Arrays multidimensionais.
- [x] Estatística descritiva.
- [x] Máscaras booleanas.
- [x] Broadcasting.
- [x] Produto matricial.
- [x] Percentis.
- [x] Correlação de Pearson.
- [x] Divisão segura.

### Etapa 2 — Marketing e CRM

- [x] Indicadores de marketing.
- [x] Simulação determinística.
- [x] Segmentação comportamental.
- [x] Identificação de clientes de alto valor.
- [x] Identificação de usuários engajados.
- [x] Validação de funil.

### Etapa 3 — Engenharia de Ferramentas

- [x] CLI interativa.
- [x] Calculadora de campanhas.
- [x] Histórico incremental CSV.
- [x] Aplicação web offline.
- [x] Importação e exportação CSV.
- [x] Histórico editável.
- [x] Heatmaps em SVG.
- [x] Temas claro e escuro.

### Etapa 4 — Evolução do Projeto

- [ ] Consolidar múltiplos históricos de campanhas.
- [ ] Implementar comparação temporal.
- [ ] Implementar análise mês a mês.
- [ ] Implementar análise por safra.
- [ ] Adicionar testes automatizados com Pytest.
- [ ] Criar arquivo `requirements.txt`.
- [ ] Adicionar capturas de tela da aplicação.
- [ ] Documentar os resultados dos benchmarks.
- [ ] Ampliar a documentação técnica das funções.

---

## 📸 Capturas de Tela

Seção reservada para futuras imagens demonstrativas.

- Dashboard no tema claro.
- Dashboard no tema escuro.
- Calculadora de campanhas.
- Histórico de comparação.
- Simulação de CRM.
- Heatmap de correlação.
- Interface CLI no PowerShell.

---

## 📚 Competências Desenvolvidas

### Ciência e Análise de Dados

- Computação numérica.
- Estatística descritiva.
- Correlação estatística.
- Segmentação de dados.
- Simulação computacional.
- Análise de indicadores.

### Engenharia de Software

- Separação de responsabilidades.
- Modularização.
- Reutilização de código.
- Validação de dados.
- Tratamento de exceções.
- Versionamento.
- Persistência de dados.
- Desenvolvimento incremental.

### Desenvolvimento Web

- HTML5.
- CSS3.
- JavaScript.
- Manipulação de dados no navegador.
- Visualização de dados com SVG.
- Aplicações web offline.

### Inteligência de Negócios

- Análise de campanhas.
- Indicadores de desempenho.
- CRM comportamental.
- Segmentação de clientes.
- Apoio à tomada de decisão.

---

## 📌 Considerações Finais

Este projeto demonstra a aplicação prática de conceitos de computação numérica, estatística e engenharia de software em um cenário de e-commerce, CRM e marketing digital.

A evolução do laboratório inicial para ferramentas interativas permite explorar não apenas o processamento dos dados, mas também sua validação, persistência, visualização e utilização como suporte à tomada de decisão.

A arquitetura foi pensada para possibilitar melhorias futuras, mantendo a simplicidade, a independência de serviços externos e a rastreabilidade das informações.

---

## 🤝 Contribuições

Sugestões, melhorias e contribuições são bem-vindas.

1. Faça um Fork do projeto.
2. Crie uma branch para sua melhoria.
3. Realize suas alterações.
4. Faça um commit.
5. Envie um Pull Request.

---

## 📄 Licença

A licença do projeto será definida em uma próxima atualização.

---

<div align="center">

### 📊 E-commerce, CRM & Marketing

**Python • NumPy • Estatística • CRM • Marketing Analytics • Engenharia de Software**

Desenvolvido como projeto de aprendizagem, experimentação e evolução profissional.

**Pra cima e avante! 🚀**

</div>
