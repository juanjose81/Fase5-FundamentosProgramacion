productos = [
    ["Hamburguesa Especial", "Plato Fuerte", 25000],
    ["Pizza Familiar", "Plato Fuerte", 45000],
    ["Gaseosa", "Bebida", 5000],
    ["Jugo Natural", "Bebida", 8000],
    ["Helado", "Postre", 12000],
    ["Cheesecake", "Postre", 22000]
]
categoria_objetivo = "Plato Fuerte"
umbral_precio = 20000
def calcular_precio_final(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral_precio:
        return precio - (precio * 0.15)
    return precio
print("\nPROMOCIÓN MENÚ RESTAURANTE")
print("-" * 50)
for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    precio_final = calcular_precio_final(
        categoria,
        precio_base
    )
    print(f"\nProducto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio base: ${precio_base}")
    print(f"Precio final: ${precio_final}")

