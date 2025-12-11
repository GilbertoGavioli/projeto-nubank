import sys
import json
from decimal import Decimal, ROUND_HALF_UP

import operacao


ROUNDING_MODE = ROUND_HALF_UP


def calcula_taxas(operacoes: list) -> list:
   
    # Estado da simulação
    total_quantity = 0
    weighted_average_cost = Decimal("0.00")
    accumulated_loss = Decimal("0.00")
    taxes = []

    for operacaoCompraVenda in operacoes:

        op_type = operacaoCompraVenda["operation"]
        unit_cost = Decimal(str(operacaoCompraVenda["unit-cost"]))
        quantity = operacaoCompraVenda["quantity"]

        # Processa a operação e atualiza o estado
        tax, total_quantity, weighted_average_cost, accumulated_loss = operacao.processa_operacao(op_type, 
         unit_cost, quantity, total_quantity, weighted_average_cost, accumulated_loss)
        # Arredonda o imposto para duas casas decimais
        rounded_tax = tax.quantize(Decimal("0.01"), rounding=ROUNDING_MODE)

        taxes.append({"tax": float(rounded_tax)})

    return taxes