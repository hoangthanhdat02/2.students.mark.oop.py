from typing import List, Optional
import traceback

class Person:
    def __init__(self, name: str, age: int):
        self._name = name
        self._age = age
    def describe(self) -> None:
        print("Name:", self._name)
        print("Age:", self._age)
    def __lt__(self, other: "Person") -> bool:
        return self._age < other._age
    def __str__(self) -> str:
        return f"My name is {self._name}. I am {self._age}."

class Employee(Person):
    def __init__(self, name: str, age: int, salary: int = 0):
        super().__init__(name, age)
        self.__salary = salary
    def set_salary(self, s: int) -> None:
        self.__salary = s
    def _get_salary(self) -> int:
        return self.__salary
    def work(self) -> None:
        print("Employee is working")

class President(Employee):
    def __init__(self, name: str, age: int, term: int = 0, salary: int = 0):
        super().__init__(name, age, salary)
        self._term = term
    def set_term(self, t: int) -> None:
        self._term = t
        print(f"Setting term to {t}")
    def work(self) -> None:
        print("President is well paid!")

class Student(Person):
    def __init__(self, name: str, age: int, marks: Optional[List[int]] = None):
        super().__init__(name, age)
        self.__marks = list(marks) if marks else []
    def add_mark(self, m: int) -> None:
        self.__marks.append(m)
    def average(self) -> float:
        return sum(self.__marks) / len(self.__marks) if self.__marks else 0.0
    def describe(self) -> None:
        super().describe()
        print("Average mark:", self.average())

class StudentManager:
    def __init__(self):
        self._students: List[Student] = []
    def input(self, data: Optional[dict] = None) -> Student:
        if data is None:
            name = input("Name: ").strip()
            age = int(input("Age: ").strip())
            marks = list(map(int, input("Marks (space sep): ").split())) if input("Add marks now? (y/n): ").lower().startswith("y") else []
        else:
            name = data["name"]; age = int(data["age"]); marks = data.get("marks", [])
        s = Student(name, age, marks)
        self._students.append(s)
        return s
    def list(self) -> None:
        for s in self._students:
            print(s)
            s.describe()
    def sort_by_age(self) -> None:
        self._students.sort()
    def find_by_name(self, name: str) -> Optional[Student]:
        return next((s for s in self._students if s._name == name), None)

if __name__ == "__main__":
    print("Macron is now President")
    macron = President("Emmanuel Macron", 43)
    macron.set_term(25)
    macron.describe()
    macron.set_salary(1000)
    macron.work()
    print(f"Macron salary is {macron._get_salary()}")
    try:
        print(f"Macron salary is {macron.__salary}")
    except AttributeError:
        traceback.print_exc()

    mgr = StudentManager()
    mgr.input({"name": "Alice", "age": 20, "marks": [85, 90, 78]})
    mgr.input({"name": "Bob", "age": 22, "marks": [70, 75]})
    print("\nStudents list:")
    mgr.list()
    mgr.sort_by_age()
    print("\nAfter sorting by age:")
    mgr.list()