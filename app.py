def calcular_desconto(preco: float, percentual: float) -> float:
    desconto = preco * (percentual / 100)
    preco_final = preco - desconto
    return round(preco_final, 2)

resultado = calcular_desconto(100, 20)
print(resultado)