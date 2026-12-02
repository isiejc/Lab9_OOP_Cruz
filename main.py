
# STEP 1: Creating a Class and Object

class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Brand: {self.brand}, Processor: {self.processor}, RAM: {self.ram}"


my_laptop = Laptop("Acer", "Ryzen 7", "16GB")

print(my_laptop.get_specs())


# STEP 2: Implementing Encapsulation

class StudentRecord:
    def __init__(self):
        self.__grades = []

    def add_grade(self, grade):
        self.__grades.append(grade)

    def get_grades(self):
        return self.__grades


student = StudentRecord()

student.add_grade(95)
student.add_grade(90)
student.add_grade(88)

print("Student Grades:", student.get_grades())


# STEP 3: Applying Inheritance

class Device:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        return f"{self.device_name} is turning on."


class Smartphone(Device):
    def power_on(self):
        return f"{self.device_name} is booting up."


device = Device("Generic Device")
phone = Smartphone("iPhone")

print(device.power_on())
print(phone.power_on())


# STEP 4: Utilizing Polymorphism

class Laptop(Device):
    def power_on(self):
        return f"{self.device_name} laptop is starting up."


def start_device(device):
    print(device.power_on())


phone = Smartphone("iPhone")
laptop = Laptop("Acer")

start_device(phone)
start_device(laptop)


# STEP 5: Using Object-Oriented Libraries

import random
import os

random_number = random.random()

print("Random Number:", random_number)
print("Operating System:", os.name)


# STEP 6: Working with Class and Static Methods

class TemperatureConverter:

    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9/5) + 32


temperature = float(input("Enter temperature in Celsius: "))

result = TemperatureConverter.celsius_to_fahrenheit(temperature)

print("Temperature in Fahrenheit:", result)


# STEP 7: Operator Overloading

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)


vector1 = Vector(5, 3)
vector2 = Vector(2, 1)

addition = vector1 + vector2
subtraction = vector1 - vector2

print("Addition:", addition.x, addition.y)
print("Subtraction:", subtraction.x, subtraction.y)


# STEP 8: Abstract Classes and Methods

from abc import ABC, abstractmethod


class Appliance(ABC):

    @abstractmethod
    def turn_on(self):
        pass


class Refrigerator(Appliance):

    def turn_on(self):
        return "Refrigerator is now cooling."


fridge = Refrigerator()

print(fridge.turn_on())


# STEP 9: Method Resolution Order (MRO)

class A:
    def show(self):
        print("Class A")


class B(A):
    def show(self):
        print("Class B")


class C(A):
    def show(self):
        print("Class C")


class D(B, C):
    def show(self):
        print("Class D")


object_d = D()

object_d.show()

print("Method Resolution Order:")
print(D.mro())
