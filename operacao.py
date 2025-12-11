import json
import compra
import venda


def processa_operacao(op_type, unit_cost, quantity, current_qty, current_avg_cost, accumulated_loss)  -> tuple:

    #tax = Decimal("0.00")

    if op_type == "buy":
       return compra.processa_compra (op_type, unit_cost, quantity, current_qty, current_avg_cost, accumulated_loss)  
   

    elif op_type == "sell":
       return venda.processa_venda (op_type, unit_cost, quantity, current_qty, current_avg_cost, accumulated_loss)  
   

