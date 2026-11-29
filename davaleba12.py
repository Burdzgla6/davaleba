# Even numbers

def evens(n):
    for i in range(n + 1):
        if i % 2 == 0:
            yield i

for number in evens(10):
    print(number)


# Squares of odd numbers

squares = (x ** 2 for x in range(1 ,11) if x % 2 != 0)

print(sum(squares))


# yield from

def my_chain(*iterables):
    for iterable in iterables:
        yield from iterable

print(list(my_chain([1, 2], (3, 4), "ab")))


# Memory Comparison

import sys

numbers_list = [i ** 2 for i in range(1, 100_001)]

numbers_generator = (i ** 2 for i in range(1, 100001))

print('list memory: ', sys.getsizeof(numbers_list))
print('generator memory: ', sys.getsizeof(numbers_generator))

# სია ინახავს ყველა 100 000 გამოთვლილ რიცხვს მეხსიერებაში.
# გენერატორი კი ყველა რიცხვს ერთდროულად არ ინახავს. ის ინახავს მხოლოდ საჭირო მდგომარეობას და რიცხვს მოთხოვნისას ითვლის.