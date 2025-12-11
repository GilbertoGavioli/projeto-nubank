from typing import Any, Literal


import json
from decimal import Decimal, ROUND_HALF_UP

EXEMPTION_THRESHOLD: Decimal = Decimal("20000.00")
TAX_RATE = Decimal("0.20")
ROUNDING_MODE = ROUND_HALF_UP



def processa_compra(op_type, unit_cost, quantity, current_qty, current_avg_cost, accumulated_loss) -> tuple:
    tax = Decimal("0.00")
    if current_qty > 0:
        
        new_total_cost = (current_qty * current_avg_cost) + (quantity * unit_cost)
        new_total_quantity = current_qty + quantity
        new_avg_cost = new_total_cost / new_total_quantity
        # O preço médio ponderado deve ser arredondado para a segunda casa decimal 
        new_avg_cost = new_avg_cost.quantize(Decimal("0.01"), rounding=ROUNDING_MODE)
    else:
        # Se não há ações, o custo médio é simplesmente o preço de compra
        new_avg_cost = unit_cost

    new_qty = current_qty + quantity
    return tax, new_qty, new_avg_cost, accumulated_loss