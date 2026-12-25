nombre = input("NOMBRE: ")
print("BIENVENIDO", nombre)

precio = int(input("Ingrese el precio del producto: "))
cantidad = int(input("Ingrese la cantidad: "))

total = precio * cantidad
print("TOTAL A PAGAR:", total)

pago = int(input("Ingrese el pago: "))

if pago >= total:
    cambio = pago - total
    print("CAMBIO:", cambio)
else:
    print("PAGO INSUFICIENTE")
    faltante = total - pago
    print("FALTANTE:", faltante)