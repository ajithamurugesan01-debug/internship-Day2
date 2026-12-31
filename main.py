student = {
    "name": "Ajay",
    "age": 21,
    "marks": 85
}

print(student)
print(student.get("name"))
print(student.items())

student.update({"marks": 90})

print(student)

students = ("Ajay", "Priya", "Kavin")

print(students)
print(students[0])

marks = {85, 90, 75, 85}

print("Student Marks:", marks)

student_details = [
    {"name": "Ajay", "marks": 85},
    {"name": "Priya", "marks": 90},
    {"name": "Kavin", "marks": 75}
]

for student in student_details:
    print(student)

def greet(name):
    return "Hello " + name

message = greet("Ajay")
print(message)

def welcome(name="Student"):
    print("Welcome", name)

welcome()
welcome("Ajay")

def add(a, b):
    return a + b

result = add(10, 20)
print("Total:", result)

numbers = [1, 2, 3, 4, 5]

squares = [x * x for x in numbers]

print("Numbers:", numbers)
print("Squares:", squares)

numbers = [1, 2, 3, 4, 5]

squares = {x: x*x for x in numbers}

print(squares)

students = ["Ajay", "Priya", "Kavin", "Rahul"]

print("Total Students:", len(students))

marks = [85, 90, 75, 80]

total = sum(marks)

print("Total Marks:", total)
marks = [85, 90, 75, 80]

print("Lowest Mark:", min(marks))
print("Highest Mark:", max(marks))
marks = [85, 90, 75, 80]

print("Sorted Marks:", sorted(marks))
students = ["Ajay", "Priya", "Kavin"]

for index, name in enumerate(students):
    print(index, name)

names = ["Ajay", "Priya", "Kavin"]
marks = [85, 90, 75]

for name, mark in zip(names, marks):
    print(name, mark)

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student("Ajay", 21)
s1.display()    
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"{self.name} earns {self.salary}"


emp = Employee("Ajay", 25000)
print(emp)
class Animal:
    def sound(self):
        print("Animal makes sound")


class Dog(Animal):
    def bark(self):
        print("Dog barks")


d = Dog()
d.sound()
d.bark()
try:
    age = int("abc")
    print(age)

except ValueError:
    print("Please enter a valid number")
    student = {"name": "Ajay", "age": 21}

try:
    print(student["city"])

except KeyError:
    print("Key not found in dictionary")
try:
    with open("data.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File not found!")
try:
    number = int("abc")
    print(number)

except ValueError:
    print("Invalid number")

finally:
    print("Program completed")   
# Write file
with open("data.txt", "w") as file:
    file.write("Welcome to Python Day 2")

print("Data written successfully")

# Read file
with open("data.txt", "r") as file:
    content = file.read()
    print("File Content:", content)   
import json

student = {
    "name": "Ajay",
    "age": 21,
    "marks": 85
}

# Write JSON file
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("JSON data saved successfully")

# Read JSON file
with open("student.json", "r") as file:
    data = json.load(file)

print(data)      
import csv

# Write CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Marks"])
    writer.writerow(["Ajay", 85])
    writer.writerow(["Priya", 90])
    writer.writerow(["Kavin", 75])

print("CSV file created successfully")

# Read CSV file
with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
import calculator

print("Addition:", calculator.add(10, 20))
print("Subtraction:", calculator.subtract(20, 10))  
def main():
    print("Python Day 2 Task Completed")

if __name__ == "__main__":
    main()   

import os
from dotenv import load_dotenv

load_dotenv()

bot_name = os.getenv("BOT_NAME")

print("Bot Name:", bot_name)  
def student_details(name: str, age: int) -> str:
    return f"Name: {name}, Age: {age}"

result = student_details("Ajay", 21)
print(result) 

class ChatBot:
    def __init__(self):
        self.name = "Python Bot"

    def add_message(self, message):
        print("You:", message)

    def get_reply(self):
        return "Hello! Welcome to Python ChatBot."

bot = ChatBot()

bot.add_message("Hi")
print(bot.name + ":", bot.get_reply())
import json

chat_history = [
    {"role": "user", "content": "Hi"},
    {"role": "bot", "content": "Hello! Welcome to Python."}
]

with open("chat_history.json", "w") as file:
    json.dump(chat_history, file, indent=4)

print("Chat history saved successfully!")
import json

try:
    with open("chat_history.json", "r") as file:
        history = json.load(file)

    for message in history:
        print(message["role"], ":", message["content"])

except FileNotFoundError:
    print("Chat history file not found!")
    import csv

marks = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        marks.append(int(row["Marks"]))

print("Average Marks:", sum(marks) / len(marks))
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))