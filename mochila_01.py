# Problema de la Mochila 0/1 usando Programación Dinámica

productos = []
volumenes = []
rentabilidades = []

print("OPTIMIZACIÓN DE PRODUCTOS - MOCHILA 0/1")
print("----------------------------------------")

n = int(input("Ingrese la cantidad de productos: "))

for i in range(n):
    print("\nProducto", i + 1)
    nombre = input("Nombre del producto: ")
    volumen = int(input("Volumen requerido: "))
    rentabilidad = int(input("Rentabilidad esperada: "))

    productos.append(nombre)
    volumenes.append(volumen)
    rentabilidades.append(rentabilidad)

capacidad = int(input("\nIngrese la capacidad máxima del almacén: "))

# Crear la matriz DP con ceros
dp = []

for i in range(n + 1):
    fila = []
    for j in range(capacidad + 1):
        fila.append(0)
    dp.append(fila)

# Llenar la matriz usando Programación Dinámica
for i in range(1, n + 1):
    for c in range(1, capacidad + 1):

        if volumenes[i - 1] <= c:
            incluir = rentabilidades[i - 1] + dp[i - 1][c - volumenes[i - 1]]
            no_incluir = dp[i - 1][c]

            if incluir > no_incluir:
                dp[i][c] = incluir
            else:
                dp[i][c] = no_incluir
        else:
            dp[i][c] = dp[i - 1][c]

# Encontrar los productos seleccionados
c = capacidad
productos_seleccionados = []

for i in range(n, 0, -1):
    if dp[i][c] != dp[i - 1][c]:
        productos_seleccionados.append(i - 1)
        c = c - volumenes[i - 1]

productos_seleccionados.reverse()

# Mostrar resultados
print("\nRESULTADOS")
print("----------------------------------------")
print("Capacidad máxima del almacén:", capacidad)
print("Rentabilidad máxima obtenida:", dp[n][capacidad])

print("\nProductos seleccionados:")

volumen_total = 0
rentabilidad_total = 0

for indice in productos_seleccionados:
    print("-", productos[indice],
          "| Volumen:", volumenes[indice],
          "| Rentabilidad:", rentabilidades[indice])

    volumen_total = volumen_total + volumenes[indice]
    rentabilidad_total = rentabilidad_total + rentabilidades[indice]

print("\nVolumen total utilizado:", volumen_total)
print("Rentabilidad total:", rentabilidad_total)