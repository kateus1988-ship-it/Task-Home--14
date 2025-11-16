# 1
# Класс «Товар» содержит следующие закрытые поля:
# название товара
# название магазина, в котором продаётся товар
# стоимость товара в рублях
# Класс «Склад» содержит закрытый массив товаров.
# Обеспечить следующие возможности:
# вывод информации о товаре со склада по индексу
# вывод информации о товаре со склада по имени товара
# сортировка товаров по названию, по магазину и по цене
# перегруженная операция сложения товаров по цене

class Product:
    def __init__(self, name, store, price):
        self.__name = name
        self.__store = store
        self.__price = price

    def get_name(self):
        return self.__name

    def get_store(self):
        return self.__store

    def get_price(self):
        return self.__price

    def __str__(self):
        return f"Товар: {self.__name}, Магазин: {self.__store}, Цена: {self.__price} руб."


class Warehouse:
    def __init__(self):
        self.__products = []

    def add_product(self, product):
        self.__products.append(product)

    def get_product_by_index(self, index):
        if 0 <= index < len(self.__products):
            return str(self.__products[index])
        else:
            return "Индекс вне диапазона"

    def get_product_by_name(self, name):
        for product in self.__products:
            if product.get_name() == name:
                return str(product)
        return "Товар не найден"

    def sort_by_name(self):
        self.__products.sort(key=lambda product: product.get_name())

    def sort_by_store(self):
        self.__products.sort(key=lambda product: product.get_store())

    def sort_by_price(self):
        self.__products.sort(key=lambda product: product.get_price())

    def __add__(self, other):
        if isinstance(other, Product):
            self.__products.append(other)
        return self


Product1 = Product("Хлеб", "Магазин1", 50)
Product2 = Product("Молоко", "Магазин2", 70)
Product3 = Product("Яблоки", "Магазин3", 30)

warehouse = Warehouse()
warehouse.add_product(Product1)
warehouse.add_product(Product2)
warehouse.add_product(Product3)

print(warehouse.get_product_by_index(1))  # Молоко

print(warehouse.get_product_by_name("Яблоки"))  # Яблоки

warehouse.sort_by_price()
for product in warehouse._Warehouse__products:
    print(product)

new_product = Product("Масло", "Магазин3", 100)
print(new_product)

total_price = sum([product.get_price() for product in warehouse._Warehouse__products])
print('Сумма всех товаров, руб: ', total_price)

