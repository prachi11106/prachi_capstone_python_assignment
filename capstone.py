# Base class Person
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display_person(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

# Derived class Student
class Student(Person):
    def __init__(self, name, age, course):
        # Call constructor of Person
        super().__init__(name, age)
        self.course = course
    
    def display_student(self):
        # Display Person details first
        self.display_person()
        print(f"Course: {self.course}")

# Derived class Exam 
class Exam(Student):
    def __init__(self, name, age, course, mark1, mark2, mark3):
        super().__init__(name, age, course)
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3
        self.total = mark1 + mark2 + mark3
    
    def display_exam(self):
        self.display_student()
        print(f"Marks: {self.mark1}, {self.mark2}, {self.mark3}")
        print(f"Total Marks: {self.total}")

# Instantiation
exam1 = Exam("prachi kaushik", 19, "BCA", 94, 88, 56)

# Display 
exam1.display_exam()