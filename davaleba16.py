# dump , load

import json

students = [
    {'first_name': 'Nika', 'last_name': 'Beridze', 'grades': [90, 85, 88]},
    {'first_name': 'Ana', 'last_name': 'Kvaratskhelia', 'grades': [100, 95, 98]},
    {'first_name': 'Giorgi', 'last_name': 'Maisuradze', 'grades': [70, 80, 75]}
]


with open('students.json', 'w', encoding='utf-8') as file:
    json.dump(students, file, ensure_ascii=False, indent=4)



def load_json(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print('JSON file is corrupted!')
        return []



loaded_students = load_json('students.json')


for student in loaded_students:
    average = sum(student['grades']) / len(student['grades'])

    print(
        student['first_name'],
        student['last_name'],
        round(average, 2)
    )


#JSONEncoder

import json
from datetime import datetime, date



class CustomSerializer(json.JSONEncoder):

    def default(self, obj):

       
        if isinstance(obj, datetime):
            return obj.isoformat()

       
        if isinstance(obj, date):
            return obj.isoformat()

        
        if isinstance(obj, set):
            return sorted(obj)

        
        return super().default(obj)



data = {
    'created': datetime(2026, 12, 16, 20, 37, 3),
    'birthday': date(1999, 5, 17),
    'tags': {'python', 'json', 'backend'}
}


result = json.dumps(data, cls=CustomSerializer)

print('Serialized data:')
print(result)



order = {
    'id': 101,
    'created_at': datetime(2026, 12, 16, 20, 37, 3),
    'items': {'milk', 'bread', 'apple'},
    'total': 12.5
}



with open('orders.json', 'w', encoding='utf-8') as file:
    json.dump(
        order,
        file,
        cls=CustomSerializer,
        ensure_ascii=False,
        indent=4
    )

print('Order saved successfully!')


# Decoder,  object_hook

import json
from datetime import datetime



def datetime_hook(obj):

    for key, value in obj.items():

        
        if key.endswith('_at') and isinstance(value, str):

            
            obj[key] = datetime.fromisoformat(value)

    return obj



with open('orders.json', 'r', encoding='utf-8') as file:

    order = json.load(file, object_hook=datetime_hook)


print(order)

print(type(order["created_at"]))


# Custom classes

import json


class Car:

    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price

    
    def to_dict(self):
        return {
            'brand': self.brand,
            'model': self.model,
            'year': self.year,
            'price': self.price
        }


    @classmethod
    def from_dict(cls, data):
        return cls(
            data['brand'],
            data['model'],
            data['year'],
            data['price']
        )

    
    def __repr__(self):
        return f'Car({self.brand}, {self.model}, {self.year}, {self.price})'



cars = [
    Car('Toyota', 'Camry', 2020, 18500.0),
    Car('BMW', 'X5', 2022, 52000.0)
]



cars_data = [car.to_dict() for car in cars]



with open('cars.json', 'w', encoding='utf-8') as file:
    json.dump(cars_data, file, ensure_ascii=False, indent=4)



with open('cars.json', 'r', encoding='utf-8') as file:
    loaded_data = json.load(file)



loaded_cars = [Car.from_dict(data) for data in loaded_data]


print(loaded_cars)


# dataclass and asdict

import json
from dataclasses import dataclass, asdict



@dataclass
class Course:
    title: str
    credits: int



@dataclass
class Teacher:
    name: str
    courses: list[Course]



teacher = Teacher(
    'Mariam javakhishvili',
    [
        Course('Python', 6),
        Course('Databases', 5)
    ]
)


teacher_data = asdict(teacher)

print('Dictionary:')
print(teacher_data)


teacher_json = json.dumps(
    teacher_data,
    ensure_ascii=False
)

print('\nJSON:')
print(teacher_json)



loaded_data = json.loads(teacher_json)


teacher_again = Teacher(
    name=loaded_data['name'],
    courses=[
        Course(**course)
        for course in loaded_data['courses']
    ]
)



print('\nRestored Teacher:')
print(teacher_again)


print(type(teacher_again))
print(type(teacher_again.courses[0]))