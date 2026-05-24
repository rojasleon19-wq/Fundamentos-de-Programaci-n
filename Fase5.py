#Nombre: Juan Diego Rojas Leon
#Grupo: 213022_288
#Programa: Ingeniería de Sistemas
#Código fuente: Autoría propia
# [ID, Nombre, Stock actual, Stock mínimo]
inventario = [
    [1, "Celulares", 35, 50],
    [2, "Laptops", 20, 100],
    [3, "Tablets", 15, 75],
    [4, "Accesorios", 50, 20]
]

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("Lista de pedidos")

for i  in inventario:
    id_producto = i[0]
    nombre_producto = i[1]
    stock_actual = i[2]
    stock_minimo = i[3]
    
    pedido = calcular_pedido(stock_actual, stock_minimo)
    
    if pedido > 0:
        print(f"Producto: {nombre_producto}, Pedido: {pedido}")
