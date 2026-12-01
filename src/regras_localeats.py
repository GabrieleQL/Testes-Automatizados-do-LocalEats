def quantidade_itens_valida(quantidade):
    if (quantidade >= 1) and (quantidade <= 10):
        return True
    
    if (quantidade == 0) or (quantidade > 10):
        return False

    if quantidade < 0:
        raise ValueError("Quantidade não pode ser negativa")
   

    