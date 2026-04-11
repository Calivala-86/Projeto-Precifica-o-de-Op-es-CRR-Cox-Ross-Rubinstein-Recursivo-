# Precificação de Opções: MODELO BINOMIAL CRR COM DIVIDENDOS

Este projeto implementa o **Modelo Binomial de Cox-Ross-Rubinstein** para precificação de opções (Call/Put) utilizando uma estrutura de **matriz bidimensional**. Esta abordagem facilita a visualização da árvore de ativos e a indução reversa para opções Europeias e Americanas.

## 1. Fundamentos Teóricos
O valor de uma opção é o valor esperado de seus fluxos de caixa futuros, descontados a uma taxa livre de risco, sob uma medida de **probabilidade de risco-neutro**.

### Equação de Precificação Discreta
De acordo com a equação abaixo, o valor da opção no tempo $t$ é:

$$C_t = \frac{1}{R} [q C_{t+h}^u + (1-q) C_{t+h}^d]$$

**Onde:**
* $R$: Fator de juros bruto ($e^{rh}$).
* $q$: Probabilidade de risco-neutro.
* $C_{t+h}^u, C_{t+h}^d$: Valores da opção nos nós de subida e descida no tempo $t+h$.

---

## 2. Configurações e Parâmetros
A construção da árvore e precificação da opção

### 🧮 Definição dos Fatores

*   **Intervalo de Tempo ($\Delta t$):**
$$\Delta t = \frac{t}{n}$$

*   **Fator de Subida ($u$):**
$$u = e^{v \cdot \sqrt{\Delta t}}$$

*   **Fator de Descida ($d$):**
$$d = \frac{1}{u}$$

*   **Probabilidade Neutra ao Risco ($q$):**
*Ajustada para considerar o rendimento de dividendos contínuos ($div$):*
$$q = \frac{e^{(rf - div) \cdot \Delta t} - d}{u - d}$$

*   **Fator de Desconto ($df$):**
*Utilizado para trazer o valor esperado dos nós futuros ao valor presente:*
$$df = e^{-rf \cdot \Delta t}$$


*   **Valor do Nó ($S_{i,j}$):**
*Representa o preço do ativo subjacente na linha $i$ e coluna $j$ da matriz:*
$$S_{i,j} = S_0 \cdot u^i \cdot d^{j-i}$$

Onde:
*   $i$ é o número de movimentos de **subida**.
*   $j$ é o passo de **tempo** atual ($j-i$ resulta no número de movimentos de descida).


---

## 3. Fases da Implementação

A lógica do algoritmo é dividida em três fases principais dentro da estrutura da matriz:

#### 1. Geração da Árvore de Ativos (Forward)
Preenchimento da matriz com os possíveis preços do ativo subjacente até o vencimento. Para cada nó $(i, j)$:
$$S_{i,j} = S_0 \cdot u^i \cdot d^{j-i}$$

#### 2. Cálculo dos Payoffs Terminais
Aplicação da função de payoff na última coluna da matriz ($j = n$). O valor depende do tipo de opção:
*   **Call:** $V_{i,n} = \max(S_{i,n} - K, 0)$
*   **Put:** $V_{i,n} = \max(K - S_{i,n}, 0)$

#### 3. Indução Reversa (Backward)
Cálculo do valor presente esperado em cada nó anterior. Para **Opções Americanas**, o código verifica se o exercício antecipado é mais vantajoso que o valor de continuação:

$$V_{i,j} = \max\left( \text{Payoff Imediato}, \underbrace{e^{-rf \cdot \Delta t} [p \cdot V_{i+1,j+1} + (1-p) \cdot V_{i,j+1}]}_{\text{Valor de Continuação}} \right)$$

*Nota: Para opções **Europeias**, considera-se apenas o Valor de Continuação.*

---

## 4. Visualização e Exportação
Visualização gráfica da árvore de preços para facilitar a análise dos caminhos.

<p align="center">
  <img src="arvore_binomial.png" alt="Árvore Binomial de Preços" width="700">
</p>

### Pré-requisitos
Para executar este projeto, você precisará das seguintes bibliotecas:
```bash
pip install -r requirements.txt






