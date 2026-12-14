# Завдання 1
#
# Створіть клас Employee, який має атрибути name та salary. Далі створіть два класи, Manager та Developer,
# які успадковуються від Employee. Клас Manager повинен мати додатковий атрибут department,
# а клас Developer - атрибут programming_language.
#
# Тепер створіть клас TeamLead, який успадковується як від Manager, так і від Developer.
# Цей клас представляє керівника з команди розробників. Клас TeamLead повинен мати всі атрибути як Manager
# (ім'я, зарплата, відділ), а також атрибут team_size, який вказує на кількість розробників у команді, якою керує керівник.

# Напишіть тест, який перевіряє наявність атрибутів з Manager та Developer у класі TeamLead

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
class Manager(Employee):
    def __init__(self, department, **kwargs):
        super().__init__(**kwargs)
        self.department = department
class Developer(Employee):
    def __init__(self, programming_language, **kwargs):
        super().__init__(**kwargs)
        self.programming_language = programming_language
class TeamLeader(Manager, Developer):
    def __init__(self, name, salary, department, programming_language, team_size):
        super().__init__(department=department, programming_language=programming_language,name=name, salary=salary)
        self.team_size = team_size

team_lead = TeamLeader(name=
"Roman", salary=8500, department="IT",programming_language= "Python", team_size=7
)

print('name:', team_lead.name)
print('salary:', team_lead.salary)
print('department:',team_lead.department)
print('programming language:', team_lead.programming_language)
print('team size:', team_lead.team_size)
print("----------")
#print(TeamLeader.__mro__)

# Завдання 2

# Створіть абстрактний клас "Фігура" з абстрактними методами для отримання площі та периметру.
# Наслідуйте від нього декілька (> 2) інших фігур, та реалізуйте математично вірні для них методи для площі та периметру.
# Властивості по типу “довжина сторони” й т.д. повинні бути приватними, та ініціалізуватись через конструктор.
# Створіть Декілька різних об’єктів фігур, та у циклі порахуйте та виведіть в консоль площу та периметр кожної.

import math
from abc import ABC, abstractmethod

class Figure(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Circle(Figure):
    def __init__(self, radius):
        self.__radius = radius
    def area(self):
        return round(math.pi * self.__radius**2, 1)
    def perimeter(self):
        return round(2 * math.pi * self.__radius, 1)

class Rectangle(Figure):
    def __init__(self, width, height):
        self.__width = width
        self.__height = height
    def area(self):
        return self.__width * self.__height
    def perimeter(self):
        return 2 * (self.__width + self.__height)

class Square(Figure):
    def __init__(self, side):
        self.__side = side
    def area(self):
        return self.__side * self.__side
    def perimeter(self):
        return self.__side * 4


circle = Circle(radius=8)
rectangle= Rectangle(width=4, height=6)
square = Square(side=3)

figures = [circle,rectangle,square]
for figure in figures:
        print("Фигура:", type(figure).__name__)
        print("Площадь:", figure.area())
        print("Периметр:", figure.perimeter())
        print("----------")

