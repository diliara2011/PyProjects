
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age: int
    grade: int


def info(student: Student):
    print(f"{student.name}, {student.age} лет, {student.grade} класс")


student1 = Student("Иван", 14, 3)
student2 = Student("Мария", 13, 7)
info(student1)
info(student2)

