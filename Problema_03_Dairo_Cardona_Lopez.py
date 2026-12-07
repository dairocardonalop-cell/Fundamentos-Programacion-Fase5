INVENTARIO = [
    ["A001", "Tornillos", 12, 30],
    ["A002", "Tuercas", 45, 30],
    ["A003", "Arandelas", 20, 20],
    ["A004", "Electrodos", 0, 25],
    ["A005", "Discos de corte", 7, 15],
    ["A006", "Guantes de trabajo", 9, 0],
]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if type(stock_actual) is not int or type(stock_minimo) is not int:
        raise ValueError("las existencias deben ser números enteros")
    if stock_actual < 0 or stock_minimo < 0:
        raise ValueError("las existencias no pueden ser negativas")
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_informe(inventario):
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    if not inventario:
        print("No hay artículos para procesar.")
        return

    print(f"{'Código':<8} {'Artículo':<22} {'Actual':>8} "
          f"{'Mínimo':>8} {'A pedir':>8}")
    print("-" * 58)
    for numero, articulo in enumerate(inventario, start=1):
        if not isinstance(articulo, list) or len(articulo) != 4:
            print(f"Registro {numero} omitido: se requieren cuatro campos.")
            continue

        codigo, nombre, stock_actual, stock_minimo = articulo
        if (not isinstance(codigo, str) or not codigo.strip()
                or not isinstance(nombre, str) or not nombre.strip()):
            print(f"Registro {numero} omitido: código o nombre inválido.")
            continue

        try:
            cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        except ValueError as error:
            print(f"Registro {numero} omitido: {error}.")
            continue

        print(f"{codigo:<8} {nombre:<22} {stock_actual:>8} "
              f"{stock_minimo:>8} {cantidad:>8}")


if __name__ == "__main__":
    generar_informe(INVENTARIO)
