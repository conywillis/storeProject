from models.product import Product

#Create a product instace 
product1 = Product("Leche", 3500, "Leche entera de vaca", 100)

print(f"Producto: {product1.name}")
print(f"Producto: {product1.price}")
print(f"Producto: {product1.description}")
print(f"Producto: {product1.stock}")

#Create another product instance
product2 = Product("Pan", 1500, "Pan integral de caja", 500)

print('\n'f"Producto: {product2.name}")
print(f"Producto: {product2.price}")
print(f"Producto: {product2.description}")
print(f"Producto: {product2.stock}")

#Create a thrid product instance
product3 = Product("Huevos", 15.500, "Docena de huevos de gallina criolla", 200)

print('\n'f"Producto: {product3.name}")
print(f"Producto: {product3.price}")
print(f"Producto: {product3.description}")
print(f"Producto: {product3.stock}")