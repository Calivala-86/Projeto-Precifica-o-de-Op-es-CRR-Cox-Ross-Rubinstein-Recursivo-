import numpy as np
import math

def crr_div(s, k, t, v, rf, div, pc, ae, n):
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