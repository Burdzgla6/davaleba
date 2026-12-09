# Product in stock

class Product:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price

        if type(stock) != int or stock < 0:
            raise ValueError('Stock must be a non-negative integer')

        self.__stock = stock

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError('Price must be greater than 0')

        self.__price = value

    @property
    def stock(self):
        return self.__stock

    def restock(self, quantity):
        if type(quantity) != int or quantity <= 0:
            raise ValueError('Quantity must be a positive integer')

        self.__stock += quantity

    def sell(self, quantity):
        if type(quantity) != int or quantity <= 0:
            raise ValueError('Quantity must be a positive integer')

        if quantity > self.__stock:
            raise ValueError('Not enough stock')

        self.__stock -= quantity


product = Product('Notebook', 3, 10)

product.price = 4
product.restock(5)
product.sell(4)

print(product.price)
print(product.stock)


# Library materials

class LibraryItem:
    def __init__(self, title):
        self._title = title

    def get_title(self):
        return self._title


class Book(LibraryItem):
    def __init__(self, title, author):
        super().__init__(title)
        self.author = author

    def book_info(self):
        return f'{self._title} — {self.author}'


class Magazine(LibraryItem):
    def __init__(self, title, issue):
        super().__init__(title)
        self.issue = issue

    def issue_info(self):
        return f'{self._title} № {self.issue}'


book = Book('The Trial', 'Franz Kafka')
magazine = Magazine('Science', 7)

print(book.get_title())
print(magazine.get_title())

print(book.book_info())
print(magazine.issue_info())


# Delivery cost

class Delivery:
    def cost(self, weight):
        raise NotImplementedError

    def describe(self, weight):
        print(f'{self.__class__.__name__} — {self.cost(weight)} GEL')


class StandardDelivery(Delivery):
    def cost(self, weight):
        return 5 + 2 * weight


class ExpressDelivery(Delivery):
    def cost(self, weight):
        return 10 + 3 * weight


class Pickup(Delivery):
    def cost(self, weight):
        return 0


deliveries = [
    StandardDelivery(),
    ExpressDelivery(),
    Pickup()
]

weight = 2
total = 0

for delivery in deliveries:
    delivery.describe(weight)
    total += delivery.cost(weight)

print(f'Sum — {total} GEL')
