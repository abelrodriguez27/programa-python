# Fase 5 - Evaluación Final POA
# Problema 3: Reabastecimiento de inventario


def cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


# Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo requerido]
inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 20, 15],
    ["A003", "Monitor", 3, 8],
    ["A004", "Cable HDMI", 12, 12],
    ["A005", "Impresora", 0, 4],
    ["A006", "Memoria USB", 7, 25],
]

print("INFORME DE REABASTECIMIENTO")
print("-" * 40)
print(f"{'Artículo':<15}{'Cantidad a pedir':>20}")
print("-" * 40)

for articulo in inventario:
    codigo, nombre, stock, minimo = articulo
    pedir = cantidad_a_pedir(stock, minimo)
    print(f"{nombre:<15}{pedir:>20}")
