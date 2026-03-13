# Este bucle permite que cuando ingresen un numero o letra + numero retorne otra vez
# y vuelva a ingresar el producto corractamente
while True:
    nombre = input("Ingrese el nombre del producto: ") # Para la lectura del nombre del producto.
    if nombre.replace(" ","").isalpha():
        break
    else:
        print("Error: El nombre solo debe contener letras.")

# Este es el Bucle de validacion del precio.
# Se repite hasta que el usuario ingrese un numero no negativo.
while True:
    try:
        precio = float(input("Ingrese el precio del producto: "))
        if precio < 0:
            print("El precio no puede ser negativo, intente nuevamente.")
            continue
        break
    except ValueError:
        print("Valor invalido. Debe ingresar un numero para el precio.")

# Este es el Bucle para validar la cantidad.
# Convierte la entrada a entero y verifica que no sea negativa.
while True:
    try:
        cantidad = int(input("ingrese la cantidad del producto: "))
        if cantidad < 0:
            print("La cantidad no puede ser negativa. Intentelo nuevamente.")
            continue
        break
    except ValueError:
        print("Valor invalido. Debe ingresar un numero entero para la cantidad.")

# Este calcula el costo total.
costo_total = precio * cantidad

# Para imprimir los datos recopilados.
print("\nDatos del producto:")
print("Nombre del producto", nombre)
print("Precio Unitario:", precio)
print("Cantidad:", cantidad)
print("Costo tola calculado:", costo_total)
