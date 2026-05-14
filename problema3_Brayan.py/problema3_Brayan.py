# Problema 3 - Auditoría de inventario
# Brayan Stiven Gallego Henao

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

inventario = [
    ["A001", "Mouse", 5, 10],
    ["A002", "Teclado", 15, 10],
    ["A003", "Monitor", 2, 5],
    ["A004", "USB 32GB", 0, 8],
    ["A005", "Parlantes", 12, 12]
]

print("=== LISTA DE PEDIDOS ===\n")
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    pedido = calcular_pedido(stock_actual, stock_minimo)
    
    if pedido > 0:
        print(f"{nombre} -> Cantidad a pedir: {pedido}")
    else:
        print(f"{nombre} -> Cantidad a pedir: 0")