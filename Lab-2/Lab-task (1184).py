import turtle as t
t.pensize(4)
t.color("red")
# Task 1
t.penup()
# triangle
t.goto(-200,5)
t.pendown()
t.circle(40,steps=3)
#square
t.penup()
t.goto(-100,5)
t.pendown()
t.circle(40,steps=4)
#pentagon
t.penup()
t.goto(0,5)
t.pendown()
t.circle(40,steps=5)
#hexagon
t.penup()
t.goto(100,5)
t.pendown()
t.circle(40,steps=6)
#octagon
t.penup()
t.goto(200,5)
t.pendown()
t.circle(40,steps=8)
#circle
t.penup()
t.goto(300,5)
t.pendown()
t.circle(40)

# Task 2
# Calculate the distance between two points

x1, y1 = input("Enter the coordinates of point P1 (x1, y1): ").split()
x2, y2 = input("Enter the coordinates of point P2 (x2, y2): ").split()
x1, y1 = float(x1), float(y1)
x2, y2 = float(x2), float(y2)
distance = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
t.penup()  
t.goto(x1, y1)
t.write("P1")
t.pendown()
t.goto(x2, y2)
t.write("P2")
t.penup()
t.goto((x1+x2)/2, (y1+y2)/2)
t.write(distance)
t.hideturtle()

#Task 3

x1, y1 = input("Enter the coordinates of point P1 (x1, y1): ").split()
x2, y2 = input("Enter the coordinates of point P2 (x2, y2): ").split()
x1, y1 = float(x1), float(y1)
x2, y2 = float(x2), float(y2)
x3 = eval(input("Enter radius :"))
d= ((x2 - x1)**2 + (y2 - (y1+x3))**2)**0.5
t.penup()
t.goto(x1, y1)
t.pendown()
t.circle(x3)
t.penup()
t.goto(x2, y2)
t.begin_fill()
t.color("blue")
t.pendown()
t.circle(2)
t.goto(x2,y2+3)
t.write("P1")
t.end_fill()
t.penup()
t.goto(x1-x3, y1-x3)
if d <= x3:
    t.write("P1 is inside the circle", font=("Arial", 18, "bold"))
else:
    t.write("P1 is outside the circle", font=("Arial", 18, "bold"))
    t.hideturtle()

#Task 4

class human:
    art1="2 legs"
    art2="2 arms"
    def fun(self):
        print("I have :",self.art1)
        print("I have :",self.art2)
h1=human()
h1.fun()

#Task 5
class circle:
    def __init__(self, r=0, s=0, t=3):
        self.r = r
        self.s = s
        self.t = t
    def draw(self):
        t.penup()
        t.goto(self.s, self.t)
        t.pendown()
        t.circle(self.r)
        t.hideturtle()

c1 = circle(100, 0, 0)
c1.draw()

t.done()
