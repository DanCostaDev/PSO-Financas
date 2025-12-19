import numpy as np
import pyswarms as ps
from objective import budget_objective

def run_pso(salario, obrigatorios, divida_atual, juros_mensal, min_pagamento_divida):
    sobra = salario - obrigatorios
    if sobra <= 0:
        raise ValueError("Não há sobra após gastos obrigatórios. Ajuste valores.")

    # bounds: dívida vai de 0..sobra, investimento 0..sobra
    lower = np.array([0.0, 0.0])
    upper = np.array([sobra, sobra])
    bounds = (lower, upper)

    options = {"c1": 1.5, "c2": 1.5, "w": 0.7}  # parâmetros comuns

    optimizer = ps.single.GlobalBestPSO(
        n_particles=80,
        dimensions=2,
        options=options,
        bounds=bounds
    )

    best_cost, best_pos = optimizer.optimize(
        budget_objective,
        iters=200,
        salario=salario,
        obrigatorios=obrigatorios,
        divida_atual=divida_atual,
        juros_mensal=juros_mensal,
        min_pagamento_divida=min_pagamento_divida
    )

    return best_cost, best_pos
