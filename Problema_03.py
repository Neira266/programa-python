# Problema 3 - Reabastecimiento de inventario
# Nombre del estudiante: Neira Mayeli Burbano Insuasty
# Grupo: 805
# Curso: Fundamentos de Programacion (213022) - Fase 5 Evaluacion Final POA

# Matriz de inventario
# Cada fila: [codigo, nombre, stock actual, stock minimo requerido]
inventario = [
    ["A001", "Tornillos", 120, 200],
    ["A002", "Guantes de seguridad", 45, 30],
    ["A003", "Cinta aislante", 10, 25],
    ["A004", "Cascos", 15, 15],
    ["A005", "Brochas", 8, 20],
    ["A006", "Tapabocas", 300, 100]
]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Devuelve cuantas unidades hay que pedir de un articulo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reporte(matriz):
    """Recorre la matriz y muestra la cantidad a pedir de cada articulo."""
    print("===== REPORTE DE REABASTECIMIENTO =====")
    articulos_a_pedir = 0
    total_unidades = 0

    for fila in matriz:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(nombre, "- Cantidad a pedir:", cantidad)

        if cantidad > 0:
            articulos_a_pedir = articulos_a_pedir + 1
            total_unidades = total_unidades + cantidad

    print("")
    print("Articulos que se deben reabastecer:", articulos_a_pedir)
    print("Total de unidades a pedir:", total_unidades)


# Programa principal
mostrar_reporte(inventario)
