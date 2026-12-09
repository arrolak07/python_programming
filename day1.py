''' 

# % modulus : remainder 
print(3%2)
print(47%72)
# // floor divivsion operator : quotient 
print(7//2)
print(5//7)
# * * exponential : equal to a^b
print(5**3)
print(4**2)
# single line comment 
""" this is a multiline comment 
Python programming 
comment ends here"""


'''

# DATA TYPES 
""" Integer: 0, -1, 7 
    Float : -27.86, 53.87
    String: 'Apple', "Python", 'Today is Monday.'
    Booleans: True , False 
    List:  list is an ordered collection which allows to store different data type items
            [0, 1, 2, 3, 4, 5]  # all are the same data types - a list of numbers
            ['Banana', 'Orange', 'Mango', 'Avocado'] # all the same data types 
            ['Banana', 10, False, 9.81] # different data types in the list 
    Dictionary: Dictionary object is an unordered collection of data in a key value pair format.
            {
                'first_name':'Keerthana',
                'last_name':'Sree',
                'country':'India',
                'age':25,
                'is_married':False,
                'skills':['SQL', 'JAVA', 'Node', 'Python']
            }
    Tuple: A tuple is an ordered collection of different data types like list but tuples can not be modified once they are created. They are immutable.
            ('Earth', 'Jupiter', 'Neptune', 'Mars', 'Venus', 'Saturn', 'Uranus', 'Mercury') # planets
    Set: A set is a collection of data types similar to list and tuple. Unlike list and tuple, set is not an ordered collection of items. Like in Mathematics, set in Python stores only unique items.
            {2, 4, 3, 5}
            {3.14, 9.81, 2.7} # order is not important in set  """   

'''

print(type(0))
print(type(-36.3))
print(type(3782))
print(type('apple'))
print(type("this is day1 python programming."))
print(type(True))
print(type({2,53,23,232}))
print(type([12,'sophia','shhh',False]))
print(type((-27,True,"Apple")))
print(type({"subject": "maths", "marks": 78}))

'''
""" Exercise Level 1: 
        1. Check the python version you are using
        2. Open the python interactive shell and do the following operations. The operands are 3 and 4.
            addition(+)
            subtraction(-)
            multiplication(*)
            modulus(%)
            division(/)
            exponential(**)
            floor division operator(//)
        3. Write strings on the python interactive shell. The strings are the following:
            Your name
            Your family name
            Your country
            I am enjoying 30 days of python
        4. Check the data types of the following data:
            10
            9.8
            3.14
            4 - 4j
            ['Asabeneh', 'Python', 'Finland']
            Your name
            Your family name
            Your country
    Exercise: Level 2
        Create a folder named day_1 inside 30DaysOfPython folder. Inside day_1 folder, create a python file helloworld.py and repeat questions 1, 2, 3 and 4. Remember to use print() when you are working on a python file. Navigate to the directory where you have saved your file, and run it.
    Exercise: Level 3
        Write an example for different Python data types such as Number(Integer, Float, Complex), String, Boolean, List, Tuple, Set and Dictionary.
        Find an Euclidean distance between (2, 3) and (10, 8). """

print(3+4)
print(3-4)
print(3*4)
print(3%4)
print(3/4)
print(3**4)
print(3//4)

print("Keerthana")
print("Arrola")
print("India")
print("I am enjoying 30 days of python")

print(type(10))
print(type(9.8))
print(type(3.14))
print(type(4-4j))      

print(type(['Asabeneh', 'Python', 'Finland']))
print(type("Keerthana"))
print(type("Arrola"))
print(type("India"))            

# Euclidean distance between (2, 3) and (10, 8)

import math
distance = math.sqrt((2-10)**2 + (3-8)**2)
print("Euclidean distance between (2, 3) and (10, 8) is:", distance)    

