# Precificação de Opções: Modelo Binomial CRR

Este notebook implementa o modelo de **Cox-Ross-Rubinstein (CRR)** utilizando os conceitos de **Indução Reversa** e **Recursão**.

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
Para construir a árvore, definimos os seguintes parâmetros por período ($h = T/n$):


| Parâmetro | Fórmula | Descrição |
| :--- | :--- | :--- |
| **Fator Up ($u$)** | $e^{\sigma\sqrt{h}}$ | Multiplicador de subida do preço |
| **Fator Down ($d$)** | $e^{-\sigma\sqrt{h}} = \frac{1}{u}$ | Multiplicador de descida |
| **Probabilidade ($q$)** | $\frac{e^{(r-div)h} - d}{u - d}$ | Probabilidade de risco-neutro |
| **Desconto ($R$)** | $e^{rh}$ | Fator de valor presente |

---

## 3. O Algoritmo: Indução Reversa
A implementação computacional segue o processo de **Backward Induction**:

1. **Construção Forward**: Gera-se a árvore de preços do ativo do tempo $0$ até $T$.
2. **Condição de Fronteira**: No tempo $T$, calcula-se o payoff intrínseco ($g(S_T)$):
   * **Call**: $\max(S_T - K, 0)$
   * **Put**: $\max(K - S_T, 0)$
3. **Cálculo Backward**: Retrocede-se na árvore aplicando a esperança descontada até chegar ao nó inicial ($t=0$).

---

## 4. Visualização e Exportação
O script gera uma visualização gráfica da árvore de preços para facilitar a análise dos caminhos.

<p align="center">
  <img src="arvore_binomial.png" alt="Árvore Binomial de Preços" width="700">
</p>

### Pré-requisitos
Para executar este projeto, você precisará das seguintes bibliotecas:
```bash
pip install numpy matplotlib





