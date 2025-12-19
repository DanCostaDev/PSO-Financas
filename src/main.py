from optimizer import run_pso

def main():
    salario = 5000.0
    obrigatorios = 2800.0
    divida_atual = 12000.0
    juros_mensal = 0.001
    min_pagamento_divida = 500.0

    best_cost, (x_debt, x_inv) = run_pso(
        salario, obrigatorios, divida_atual, juros_mensal, min_pagamento_divida
    )

    sobra = salario - obrigatorios
    print("\n=== PLANO ÓTIMO (1 mês) ===")
    print(f"Sobra após obrigatórios: R$ {sobra:,.2f}")
    print(f"Pagar dívida:          R$ {x_debt:,.2f}")
    print(f"Investir:             R$ {x_inv:,.2f}")
    print(f"Folga (caixa):        R$ {sobra - (x_debt + x_inv):,.2f}")
    print(f"Custo (quanto menor melhor): {best_cost:.6f}")

if __name__ == "__main__":
    main()
