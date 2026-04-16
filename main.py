from models.product import Product
from models.service import Service

#Create a product instace 
product1 = Product("Leche", 3500, "Leche entera de vaca", 100)

print(f"Producto: {product1.get_name()}")
print(f"Producto: {product1.get_price()}")
print(f"Producto: {product1.description}")
print(f"Producto: {product1.get_stock()}")

#Create another product instance
product2 = Product("Pan", 1500, "Pan integral de caja", 500)

print('\n'f"Producto: {product2.get_name()}")
print(f"Producto: {product2.get_price()}")
print(f"Producto: {product2.description}")
print(f"Producto: {product2.get_stock()}")

#Create a thrid product instance
product3 = Product("Huevos", 15.500, "Docena de huevos de gallina criolla", 200)

print('\n'f"Producto: {product3.get_name()}")
print(f"Precio: {product3.get_price()}")
print(f"Descripción: {product3.description}")
print(f"Stock: {product3.get_stock()}")

#Service instances

service1 = Service("Cleaning", 15000, "Profesional cleaning", 30)
print('\n'f"Sevicio: {service1.get_name()}")
print(f"Precio: {service1.get_price()}")
print(f"Descripción: {service1.description}")
print(f"Duración: {service1.get_duration()}")