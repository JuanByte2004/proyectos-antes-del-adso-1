productos = ["guantes", "tapabocas", "cascos"]

productos.append("gafas")

productos.remove("cascos") 

print("TOTAL DE PRODUCTOS:", len(productos))

for producto in productos:
    print(f"Producto disponible: {producto}")
