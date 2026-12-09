'''

# Built-in functions 

print("Hello, World!")  # Prints a message to the console
print(type(10))  # Returns the type of the object
print(int(float('837.34')))  # Converts a string to an integer
print(input("Enter your name: "))  # Prompts the user for input
print(min(1, 2, 3))  # Returns the smallest value
print(max([63,9,263,849,9999]))  # Returns the largest value
print(sum([1, 2, 3, 4]))  # Returns the sum of all items in an iterable


# Variables 
""" Python Variable Name Rules

1. A variable name must start with a letter or the underscore character
2. A variable name cannot start with a number
3. A variable name can only contain alpha-numeric characters and underscores (A-z, 0-9, and _ )
4. Variable names are case-sensitive (firstname, Firstname, FirstName and FIRSTNAME) are different variables.  """

print('Hello, World!') # The text Hello, World! is an argument
print('Hello',',', 'World','!') # it can take multiple arguments, four arguments have been passed
print(len('Hello, World!')) # it takes only one argument

first_name = input("Enter Your First Name: ")
age = input("Enter Your Age: ")
print(first_name)
print(age)

school, standard, section = "MNR", 10, "A"
print(school, standard, section) # it can take multiple arguments, three arguments have been passed

# Casting is the process of converting a variable from one data type to another. In Python, we can use the following functions to cast variables:

num_int = 10
print("num_int:", num_int)

num_float = float(num_int)  # convert integer to float
print("num_float:", num_float)

num_str = "73.5"
print("num_str:", num_str)

num_int_from_str = int(float(num_str))  # convert string to integer
print("num_int_from_str:", num_int_from_str)

num_str = "Keerthana"
print(list(num_str))  # convert string to list of characters

'''


# Exercise Level 1:

# Day 2: 30 Days of python programming

first_name = "Keerthana"
last_name = "Sree"
full_name = "Keerthana Sree"
country = "India"
city = "Hyderabad"
age = 25
year = 2026
is_married = False
is_true = True
is_light_on = True
school, standard, section = "MNR", 10, "A"

# Exercise Level 2:

print(type(first_name))  # str
print(type(last_name))  # str
print(type(full_name))  # str
print(type(country))  # str
print(type(city))  # str
print(type(age))  # int
print(type(year))  # int
print(type(is_married))  # bool
print(type(is_true))  # bool
print(type(is_light_on))  # bool


print(len(first_name))  # 9

print(len(first_name) < len(last_name))

num_one = 5
num_two = 4
print("Total:", num_one + num_two)
print("Difference:", num_two - num_one)
print("Product:", num_two * num_one)
print("Division:", num_one / num_two)
print("Remainder:", num_two % num_one)
print("Exponent:", num_one ** num_two)
print("Floor Division:", num_one // num_two)

radius = 30
area_of_circle = 3.14 * radius ** 2
cirumference_of_circle = 2 * 3.14 * radius
print("Area of Circle:", area_of_circle)
print("Circumference of Circle:", cirumference_of_circle)

radius = input("Enter the radius of a circle: ")
area_of_circle = 3.14 * float(radius) ** 2

print("Area of Circle:", area_of_circle)

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
full_name = first_name + " " + last_name
print("Full Name:", full_name)

country = input("Enter your country: ")
city = input("Enter your city: ")
age = input("Enter Age: ")
print("Country:", country)
print("City:", city)
print("Age:", age)

