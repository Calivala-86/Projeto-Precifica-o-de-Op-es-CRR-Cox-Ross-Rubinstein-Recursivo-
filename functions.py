import numpy as np
import math
import matplotlib.pyplot as plt

def crr_div(s, k, t, v, rf, div, pc, ae, n):
    """
    MODELO BINOMIAL CRR COM DIVIDENDOS
    
    Parâmetros
    ==========
    s   : float
        preço atual do ativo
    k   : float
        preço de exercício
    t   : float
        tempo até o vencimento em anos
    v   : float
        volatilidade anualizada
    rf  : float
        taxa de juros livre de risco
    div : float
        taxa de dividendos proporcionais
    pc  : int
        tipo de opção (1 para Call, 0 para Put)
    ae  : int 
        estilo da opção (1 para Americana, 0 para Europeia)
    n   : int
        número de passos na árvore
    """
    
    h = t / n
    u = math.exp(v * math.sqrt(h))
    d = 1 / u
    R = math.exp(rf * h)
    q = (math.exp((rf - div) * h) - d) / (u - d)
    
    stktree = np.zeros((n + 1, n + 1))
    stktree[0, 0] = s
    
    for i in range(1, n + 1):
        stktree[0, i] = stktree[0, i - 1] * u
        for j in range(1, i + 1):
            stktree[j, i] = stktree[j - 1, i - 1] * d

    optval = np.zeros((n + 1, n + 1))
    for j in range(n + 1):
        if pc == 1:
            optval[j, n] = max(0, stktree[j, n] - k)
        else:
            optval[j, n] = max(0, k - stktree[j, n])

    for i in range(n - 1, -1, -1):
        for j in range(i + 1):
            valor = (q * optval[j, i + 1] + (1 - q) * optval[j + 1, i + 1]) / R
            if ae == 1:
                payoff = max(0, stktree[j, i] - k) if pc == 1 else max(0, k - stktree[j, i])
                optval[j, i] = max(valor, payoff)
            else:
                optval[j, i] = valor
    return optval[0, 0]

def plot_binomial_tree(s, t, v, n):
    """
    Gera uma visualização da árvore de preços do ativo.
    """
    h = t / n
    u = math.exp(v * math.sqrt(h))
    d = 1 / u
    
    plt.figure(figsize=(10, 6))
    
    for i in range(n + 1):
        for j in range(i + 1):
            price = s * (u ** (i - j)) * (d ** j)
            x = i
            y = (i - 2 * j)
            
            plt.plot(x, y, 'bo', markersize=10, alpha=0.6)
            plt.text(x + 0.1, y, f'{price:.2f}', verticalalignment='center', fontsize=9)
            
            if i < n:
                plt.plot([i, i + 1], [y, y + 1], 'g-', alpha=0.3)
                plt.plot([i, i + 1], [y, y - 1], 'r-', alpha=0.3)

    plt.title(f"Árvore Binomial de Preços (n={n} passos)")
    plt.xlabel("Passos de Tempo")
    plt.ylabel("Nível de Preço (Esquema)")
    plt.grid(True, linestyle='--', alpha=0.5)
    
    # Nome do arquivo simplificado para evitar erros no GitHub
    plt.savefig("arvore_binomial.png", bbox_inches="tight")
    plt.show()
