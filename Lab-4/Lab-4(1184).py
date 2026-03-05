# Question no 1:

class Loan:
    def __init__(self):
        self.__annualInterestRate = 2.5
        self.__numberOfYears = 1
        self.__loanAmount = 1000
        self.__borrower = ""

    
    def getAnnualInterestRate(self):
        return self.__annualInterestRate

    def getNumberOfYears(self):
        return self.__numberOfYears

    def getLoanAmount(self):
        return self.__loanAmount

    def getBorrower(self):
        return self.__borrower

    def setAnnualInterestRate(self, annualInterestRate):
        self.__annualInterestRate = annualInterestRate

    def setNumberOfYears(self, numberOfYears):
        self.__numberOfYears = numberOfYears

    def setLoanAmount(self, loanAmount):
        self.__loanAmount = loanAmount

    def setBorrower(self, borrower):
        self.__borrower = borrower

    
    def getMonthlyPayment(self):
        monthlyInterestRate = self.__annualInterestRate / 1200
        monthlyPayment = self.__loanAmount * monthlyInterestRate / \
                         (1 - (1 / ((1 + monthlyInterestRate) ** (self.__numberOfYears * 12))))
        return monthlyPayment

    
    def getTotalPayment(self):
        return self.getMonthlyPayment() * self.__numberOfYears * 12



loan = Loan()
loan.setBorrower("Ali")
loan.setLoanAmount(5000)
loan.setNumberOfYears(3)
loan.setAnnualInterestRate(5)

print("Monthly Payment:", loan.getMonthlyPayment())
print("Total Payment:", loan.getTotalPayment())

# Queestion no 2:

class BMI:
    def __init__(self, name, age, weight, height):
        self.__name = name
        self.__age = age
        self.__weight = weight      
        self.__height = height      

    def getbmi(self):
        return self.__weight / (self.__height ** 2)

    def getStatus(self):
        bmi = self.getbmi()
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"

    def getName(self):
        return self.__name

    def getAge(self):
        return self.__age

    def getWeight(self):
        return self.__weight

    def getHeight(self):
        return self.__height



person = BMI("Assam", 20, 71, 1.75)
print("BMI:", person.getbmi())
print("Status:", person.getStatus())

# Question no 3:

class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __sub__(self, other):
        return Complex(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other):
        return Complex(self.real * other.real ,self.imag * other.imag)

    def __truediv__(self, other):
        return Complex(self.real / other.real, self.imag / other.imag)

    def __str__(self):
        return f"{self.real} + {self.imag}i"


# Example
c1 = Complex(4, 5)
c2 = Complex(2, 3)
print("Subtraction:", c1 - c2)
print("Multiplication:", c1 * c2)
print("Division:", c1 / c2)

# Question no 4:

import math
class RationalNumber:
    def __init__(self, numerator, denominator):
        if denominator == 0:
            raise ValueError("Denominator cannot be zero")

        if denominator < 0:
            numerator = -numerator
            denominator = -denominator

        gcd = math.gcd(numerator, denominator)
        self.num = numerator // gcd
        self.den = denominator // gcd

    def __add__(self, other):
        return RationalNumber(self.num * other.den + other.num * self.den,
                              self.den * other.den)

    def __sub__(self, other):
        return RationalNumber(self.num * other.den - other.num * self.den,
                              self.den * other.den)

    def __mul__(self, other):
        return RationalNumber(self.num * other.num,
                              self.den * other.den)

    def __truediv__(self, other):
        return RationalNumber(self.num * other.den,
                              self.den * other.num)

  
    def __eq__(self, other):
        return self.num == other.num and self.den == other.den

    def __lt__(self, other):
        return self.num * other.den < other.num * self.den

    def __str__(self):
        return f"{self.num}/{self.den}"



r1 = RationalNumber(2, 4)
r2 = RationalNumber(1, 3)
print("Addition:", r1 + r2)
print("Equal:", r1 == r2)


# Question no 5:

class Polynomial:
    def __init__(self, terms=None):
    
        self.terms = terms if terms else []

    def __add__(self, other):
        return Polynomial(self.terms + other.terms)

    def __sub__(self, other):
        neg_terms = [(-c, e) for c, e in other.terms]
        return Polynomial(self.terms + neg_terms)

    def __mul__(self, other):
        result = []
        for c1, e1 in self.terms:
            for c2, e2 in other.terms:
                result.append((c1 * c2, e1 + e2))
        return Polynomial(result)

    def __iadd__(self, other):
        self.terms += other.terms
        return self

    def __isub__(self, other):
        self.terms += [(-c, e) for c, e in other.terms]
        return self

    def __imul__(self, other):
        self.terms = (self * other).terms
        return self

    def __str__(self):
        return " + ".join([f"{c}x^{e}" for c, e in self.terms])



p1 = Polynomial([(2, 2), (3, 1)])
p2 = Polynomial([(1, 1), (4, 0)])

print("Addition:", p1 + p2)
print("Multiplication:", p1 * p2)