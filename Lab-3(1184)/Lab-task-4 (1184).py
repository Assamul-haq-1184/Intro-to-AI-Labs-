#Q1
class Add:
    def __init__(self, a):
        self.a = a
    def __add__(self, other):
        return self.a + other.a
obj1 = Add(1.5)
obj2 = Add(2.6)
ob3 = Add("Lahore")
obj4 = Add("Faisalabad")
print(obj1 + obj2)
print(ob3 + obj4)

#Q2
class A:
    def __init__(self, a):
        self.a = a
    def __lt__(self, other):
        if(self.a < other.a):
            return "Object 1 is less than Object 2"
        else:
            return "Object 1 is Greater than Object 2"
    def __eq__(self, value):
        if(self.a == value.a):
            return "Object 1 is equal to Object 2"
        else:
            return "Object 1 is not equal to Object 2"
obj1 = A(22)
obj2 = A(20)
print(obj1 < obj2)
print(obj1 == obj2)

#Q3
class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
    def __printname__(self):
        print(self.fname, self.lname)

class Student(Person):
    pass
x = Student("Tahir", "Khan")
x.__printname__()

#Q4
class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
    def __printname__(self):
        print(self.fname, self.lname)

class Student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)
        self.year = year
    def __printname__(self):
        super().__printname__()
        print("Year:", self.year)
person = Person("ALi", "Khan")
x = Student("Tahir", "Khan", 2024)
person.__printname__()
x.__printname__()


