from typing import Any, Literal


import json
from decimal import Decimal, ROUND_HALF_UP

EXEMPTION_THRESHOLD: Decimal = Decimal("20000.00")
TAX_RATE = Decimal("0.20")
ROUNDING_MODE = ROUND_HALF_UP


def processa_venda(op_type, unit_cost, quantity, current_qty, current_avg_cost, accumulated_loss) -> tuple:
        tax = Decimal("0.00")
             # 2. Operação de Venda (Sell)
        tax = Decimal("0.00")
        # O desafio garante que não haverá vendas maiores do que a quantidade atual[cite: 41].
        new_qty = current_qty - quantity
        new_avg_cost = current_avg_cost  # A venda não muda o custo médio

        # Regra de Isenção: Valor total da operação <= R$ 20000,00 
        # O valor total é (custo unitário de VENDA * quantidade)
        total_operation_value = unit_cost * quantity
        is_exempt = total_operation_value <= EXEMPTION_THRESHOLD

        # Cálculo do Lucro/Prejuízo Bruto (sem considerar o prejuízo acumulado)
        total_cost_basis = current_avg_cost * quantity
        gain_loss_brute = total_operation_value - total_cost_basis

        if gain_loss_brute < Decimal("0.00"):
          
            # O valor do prejuízo é positivo, por isso -gain_loss_brute
            accumulated_loss += -gain_loss_brute
            #tax = Decimal("0.00")

        elif gain_loss_brute > Decimal("0.00"):
            # B. Operação com Lucro

            if is_exempt:
                # B.1. Lucro, mas com Isenção (Venda total <= R$ 20.000,00)
                # Não paga imposto E NÃO deduz o prejuízo acumulado.
                tax = Decimal("0.00")
            else:
                # B.2. Lucro e acima do limite de isenção

                taxable_profit = gain_loss_brute - accumulated_loss
                
                if taxable_profit < Decimal("0.00"):
                    # O prejuízo acumulado cobre totalmente o lucro
                    accumulated_loss = -taxable_profit # Atualiza o prejuízo remanescente
                    taxable_profit = Decimal("0.00")
                    #tax = Decimal("0.00")
                else:
                    # O lucro é tributável (total ou parcialmente)
                    accumulated_loss = Decimal("0.00") # Prejuízo totalmente deduzido

                    # 2. Aplica a alíquota de 20% sobre o lucro tributável [cite: 30]
                    tax = taxable_profit * TAX_RATE

        # Se todas as ações foram vendidas, o custo médio volta a ser 0
        if new_qty == 0:
            new_avg_cost = Decimal("0.00")
        
        return tax, new_qty, new_avg_cost, accumulated_loss
    # Se a operação não for 'buy' ou 'sell', retorna o estado inalterado
