#Nombre del estudiante:Angela Veloza
#Grupo:213022A_2202
#Programa:Ingenieria en sistemas
#Codigo fuente:Autoria propia
    
# Programa: Promocion para productos de un menu de restaurante de comidas rapidas

# Matriz del menu:
# [Nombre del Producto, Categoria, Precio Base]

print("=" * 60)
print("🍕 ¡BIENVENIDO A COMIDAS RÁPIDAS MANU! 🍟🥪")
print("=" * 60)

menu = [
       ["🍔 Hamburguesa Doble", "Hamburguesas", 35000],
    ["🍕 Pizza Familiar", "Pizzas", 48000],
    ["🌭 Perro Caliente Especial", "Perros calientes", 24000],
    ["🍟 Salchipapas", "Salchipapas", 27000],
    ["🥪 Sandwich de Pollo", "Sandwiches", 16000],
    ["🥛 Malteada de Vainilla", "Bebidas", 12000]
]

# Constantes de la promocion
CATEGORIA_OBJETIVO = "Hamburguesas"
UMBRAL_PRECIO = 22000
DESCUENTO = 0.15


# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base * (1 - DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los productos y calcular sus precios finales
print("==============================================")
print("       RESTAURANTE DE COMIDAS RAPIDAS ")
print("==============================================")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("\nProducto:", nombre)
    print("Categoría:", categoria)
    print("Precio base: $", format(precio_base, ",.0f"))
    print("Precio final: $", format(precio_final, ",.0f"))

print("\n==============================================")
print("Promocion aplicada: 15% de descuento")
print("Categoria objetivo:", CATEGORIA_OBJETIVO)
print("Precio mayor a: $", format(UMBRAL_PRECIO, ",.0f"))
print("==============================================") 

print()
print("=" * 60)
print(" 👍¡GRACIAS POR VISITAR COMIDAS RÁPIDAS MANU! 👍")