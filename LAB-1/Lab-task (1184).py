# Slide Number 18

age = 69
salary = 16784.4
name = "Kainat"	
x=y=z=50
i, j, k = "Banana","HI","LOC"
# Output
print("age = ",age) 
print("Salaray = ", salary) 
print("Name=", name)

# SLide number 20

name=input("Enter your name:")
age=int(input("Enter your age:"))
salary=float(input("Enter your salary:"))

# SLide number 22

x="Muhammad Talha"
print ("Complete Strinf is = ",x)
print ("Index string is = ",x[0])
print ("Slicing String is = ",x[0:5])

# SLide number 23

a = " Hello, Mam! "
print(len(a))
print(a.strip()) 
print(a.lower())
print(a.upper())
print(a.replace("H", "J"))

# SLide number 29

a = 13
b = 33
print(a > b) 
print(a < b) 
print(a == b) 
print(a != b) 
print(a >= b) 
print(a <= b) 

# SLide number 32

a=60
b=20
print("a=",bin(a),"\nb=",bin(b)) 
print("a&b=",bin(a&b))
print("a|b=",bin(a|b))
print("a^b=",bin(a^b))
print("a|b=",bin(a|b))
print("~a=",bin(~a))
print("a<<2=",bin(a<<2))
print("a>>b=",bin(a>>2))

# SLide number 38

a=10
if a%2==0:
    if a%5==0:
        print ("Number is Devided by both 5&2.")
if a==10:
    print ("A is 10")
elif a==11:
    print ("A is 11")
else:
    print("A is not present.")

# SLide number 43

def add(x,y,z=0):
    print("Addition is : ",x+y+z)

def mul(x,y,z=1):
    print("Multiplication is : ",x*y*z)

def dev(x,y,z=1):
    print("Devision is: ",x/y/z)

a,b,c=10,11,13

add(a,b,c)
mul(a,b,c)
dev(a,b,c)
