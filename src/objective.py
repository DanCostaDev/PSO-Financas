import numpy as np

def budget_objective(X, salario, obrigatorios, divida_atual, juros_mensal, min_pagamento_divida,
                     retorno_invest_mensal=0.008, w_juros=1.0, w_retorno=0.6, w_penal=50.0):
    """
    X: np.ndarray shape (n_particles, 2) -> [x_debt, x_inv]
    Retorna: np.ndarray shape (n_particles,) com custo (quanto menor, melhor)
    """
    x_debt = X[:, 0]
    x_inv  = X[:, 1]

    sobra = salario - obrigatorios
    # custo inicial
    cost = np.zeros(X.shape[0], dtype=float)

    # 1) Restrições com penalidade
    # não pode gastar mais do que sobra
    excesso = np.maximum(0.0, (x_debt + x_inv) - sobra)
    cost += w_penal * excesso

    # pagamento mínimo da dívida
    falta_min = np.maximum(0.0, min_pagamento_divida - x_debt)
    cost += w_penal * falta_min

    # não negatividade
    neg = np.maximum(0.0, -x_debt) + np.maximum(0.0, -x_inv)
    cost += w_penal * neg

    # 2) Dinâmica simples do mês (dívida após pagamento + juros)
    # dívida depois de pagar:
    divida_pos_pag = np.maximum(0.0, divida_atual - x_debt)
    # juros sobre a dívida remanescente:
    juros = divida_pos_pag * juros_mensal

    # 3) Retorno do investimento (aprox. mensal)
    retorno = x_inv * retorno_invest_mensal

    # 4) Objetivo: minimizar juros e incentivar retorno
    cost += w_juros * juros
    cost += -w_retorno * retorno

    return cost
