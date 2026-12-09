# OPERATORS 

""" 1. ASSIGNMENT OPERATORS 
        = , +=, -=, *=, /=, %=, //=, **=, &=, |=, ^=, <<=, >>=
        we generally go from left to right side 
    So, eg; x /= 5 => x = x/5

    2. ARITHMATIC OPERATORS 
        Addition(+): a + b
        Subtraction(-): a - b
        Multiplication(*): a * b
        Division(/): a / b
        Modulus(%): a % b
        Floor division(//): a // b
        Exponentiation(**): a ** b

# Calculating area of a circle
radius = 10                                 # radius of a circle
area_of_circle = 3.14 * radius ** 2         # two * sign means exponent or power
print('Area of a circle:', area_of_circle)

# Calculating area of a rectangle
length = 10
width = 20
area_of_rectangle = length * width
print('Area of rectangle:', area_of_rectangle)

# Calculating a weight of an object
mass = 75
gravity = 9.81
weight = mass * gravity
print(weight, 'N')                         # Adding unit to the weight

# Calculate the density of a liquid
mass = 75 # in Kg
volume = 0.075 # in cubic meter
density = mass / volume # 1000 Kg/m^3
print(density, 'Kg/m^3') # Adding unit to the density

3. COMPARISON OPERATORS 

Equal = ; Not Equal !=
Greater than > ; Greater than or equal >=
Less than < ; Less than or Equal to <=

-> is: Returns true if both variables are the same object(x is y)
-> is not: Returns true if both variables are not the same object(x is not y)
-> in: Returns True if the queried list contains a certain item(x in y)
-> not in: Returns True if the queried list doesn't have a certain item(x not in y)

print('1 is 1', 1 is 1)                   # True - because the data values are the same
print('1 is not 2', 1 is not 2)           # True - because 1 is not 2
print('A in Asabeneh', 'A' in 'Asabeneh') # True - A found in the string
print('B not in Asabeneh', 'B' in 'Asabeneh') # False - there is no uppercase B
print('coding' in 'coding for all') # True - because coding for all has the word coding
print('a in an:', 'a' not in 'an')      # False
print('4 is 2 ** 2:', 4 is 2 ** 2)   # True


4. LOGICAL OPERATORS 

AND : Returns TRUE if both statements are TRUE.
OR : Returns TRUE if any one statement is TRUE. 
NOT: reverses the result if True gives False and vice versa. 

print(3 > 2 and 4 > 3) # True - because both statements are true
print(3 > 2 and 4 < 3) # False - because the second statement is false
print('True and True: ', True and True)
print('True and False: ', True and False)
print(3 > 2 or 4 < 3)  # True - because one of the statements is true
print(3 < 2 or 4 < 3)  # False - because both statements are false
print('True or False:', True or False)
print(not 3 > 2)     # False - because 3 > 2 is true, then not True gives False
print(not True)      # False - Negation, the not operator turns true to false
print(not False)     # True
print(not not True)  # True
print(not not False) # False

"""

# ***** Exercises : DAY 3 *******

age = 25
height = 5.5
complex_num = 1+5j

base_of_triangle = 20 
height_of_triangle = 10 
area_of_triangle = base_of_triangle * height_of_triangle * 0.5
print("Area of Triangle: ", area_of_triangle)

side_a = 5 
side_b = 4
side_c = 3 
perimeter = side_a + side_b + side_c 
print("Perimeter of triangle: ", perimeter)


rec_length = float(input("Enter Length of Rectangle: "))
rec_breadth = float(input("Enter Breadth of Rectangle: "))
rec_area = (rec_length * rec_breadth )
print("Area of Rectangle: ", rec_area)
rec_perimeter = 2 * (rec_length + rec_breadth)
print("Perimeter of Rectangle: ", rec_perimeter)


circle_radius = float(input("Enter Circle Radis: "))
print("Area of Circle: ", 3.14 * circle_radius ** 2)
print("Circumference of Circle: ", round(2 * 3.14 * circle_radius),2)


x1 , x2 = 1,2 
y1 = (2 * x1) - 2
y2 = (2 * x2) - 2 

slope_linear = (y2 -y1)/(x2 - x1)
print("Linear_slope of y=2x-2: ", slope_linear)


import math 
x1, y1, x2, y2 = 2, 2, 6, 10
euclidean_distance = math.sqrt(((x1-x2)**2)+((y1-y2)**2))
print("Euclidean_Distance: ", round((euclidean_distance),2))
slope = (y2-y1)/(x2-x1)
print("Slope: ", slope)

print("Comparing Two slopes: ", slope > slope_linear)
print("Comparing Two slopes: ", slope != slope_linear)
print("Comparing Two slopes: ", slope <= slope_linear)

print("Comparing Python and Dragon lengths: ", len("python")>len("dragon"))
print("is on in python and dragon:", "on" in "python" and "dragon")
print("Checking Jargon in sentence: ","jargon" in "hope this course is not full of jargon")
print("Check no on: ", "on" not in "dragon" and "python")

len_py =  len("python")
print("length_of_python: ", len_py )
print("Float coversion: ", float(len_py))
print("String conversion; ", str(len_py))



num = int(input("Enter a number: "))
print("The number is even number: ", num%2==0)

print("Floor division: ", (7//3) == int(2.7))

print("Type check: ", type("10") == type(10))
print("Type check:", (int(float("9.8"))) == (10)) 


#calculating pay of the person
hours = int(input("Enter Hours worked: "))
rate_per_hour = float(input("Enter the rate:"))
print("Weekly earning: ", 7 * hours * rate_per_hour ,"$")

# calculating how many min a person lived 

years = int(input("Enter years lived: "))
print("Seconds lived until now is: ", 60 * 60 * 24 * 365 * years)

# python pattern script 

z1 = int(input("Enter value 1: "))
z2 = int(input("Enter value 2: "))
z3 = int(input("Enter value 3: "))
z4 = int(input("Enter value 4: "))
z5 = int(input("Enter value 5: "))

print(z1,z1**0,z1**1,z1**2,z1**3)
print(z2,z2**0,z2**1,z2**2,z2**3)
print(z3,z3**0,z3**1,z3**2,z3**3)
print(z4,z4**0,z4**1,z4**2,z4**3)
print(z5,z5**0,z5**1,z5**2,z5**3)