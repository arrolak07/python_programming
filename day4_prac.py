# EXERCISE DAY 4 

"""
1. Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
2. Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
3. Declare a variable named company and assign it to an initial value "Coding For All".
4. Print the variable company using print().
5. Print the length of the company string using len() method and print().
6. Change all the characters to uppercase letters using upper() method.
7. Change all the characters to lowercase letters using lower() method.
8. Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
9. Cut(slice) out the first word of Coding For All string.
10. Check if Coding For All string contains a word Coding using the method index, find or other methods.
11. Replace the word coding in the string 'Coding For All' to Python.
12. Change "Python for Everyone" to "Python for All" using the replace method or other methods.
13. Split the string 'Coding For All' using space as the separator (split()) .
"Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
What is the character at index 0 in the string Coding For All.
What is the last index of the string Coding For All.
What character is at index 10 in "Coding For All" string.
Create an acronym or an abbreviation for the name 'Python For Everyone'.
Create an acronym or an abbreviation for the name 'Coding For All'.
Use index to determine the position of the first occurrence of C in Coding For All.
Use index to determine the position of the first occurrence of F in Coding For All.
Use rfind to determine the position of the last occurrence of l in Coding For All People.
Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
Use rindex to find the position of the last occurrence of the word because in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
Find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
Does 'Coding For All' start with a substring Coding?
Does 'Coding For All' end with a substring coding?
'   Coding For All      '  , remove the left and right trailing spaces in the given string.
Which one of the following variables return True when we use the method isidentifier():
30DaysOfPython
thirty_days_of_python
The following list contains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
Use the new line escape sequence to separate the following sentences.
I am enjoying this challenge.
I just wonder what is next.
Use a tab escape sequence to write the following lines.
Name      Age     Country   City
Asabeneh  250     Finland   Helsinki
Use the string formatting method to display the following:
radius = 10
area = 3.14 * radius ** 2
The area of a circle with radius 10 is 314 meters square.
Make the following using string formatting methods:
8 + 6 = 14
8 - 6 = 2
8 * 6 = 48
8 / 6 = 1.33
8 % 6 = 2
8 // 6 = 1
8 ** 6 = 262144



"""

"""
string = ['Thirty', 'Days', 'Of', 'Python']
result_string = 'Thirty '+ 'Days '+ 'Of '+ 'Python'
print(result_string) 

string1 = ['Coding', 'For' , 'All']
result_string1 = 'Coding '+ 'For ' + 'All'
print(result_string1)

company = "Coding For All"
print(company)
print(len(company))

print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())

print(company[7:])

"""
company = "Coding For All"
print(company.find("Coding"))
print(company.rfind("Coding"))
print(company.index("Coding"))
print(company.rindex("Coding"))


print(company.replace("Coding", "Python"))

s1 = "Python For Everyone"
print(s1.replace("Everyone", "All"))

print(company.split(" "))

companies = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(companies.split(", "))

print(company[0])

last_index = len(company)-1
print(company[last_index])

print(company[10])


x = "Python for Everyone"
y = "Coding for all"
x1 = "PyEve"
y2 = "CodeAll"

print(y.index("C"))
print(x.index("f"))

print(y.rindex("i"))

sen = "You cannot end a sentence with because because because is a conjunction" 
print(sen.index("because"))

print(sen.rindex("because"))

s_sen = "because"
sen_b = sen.replace("because", "")
print(sen_b.replace("  "," ").strip()) # need to check againn 


print(company.startswith("Coding"))
print(company.endswith("coding"))

xy = "   Coding For All      "
print(xy.strip())

a = "30DaysOfPython"
b = "thirty_days_of_python"

print(a.isidentifier())
print(b.isidentifier())


python_lib = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print("# ".join(python_lib))

print("I am enjoying this challenge.\nI just wonder what is next.")

print("Name\tAge\tCountry\tCity")
print("Asabeneh\t250\tFinland\tHelsinki")


radius = 10
area = 3.14 * radius ** 2
print("The area of circle with {} is {:.2f} meters square.".format(radius,area))

a = int(input("Enter number 1:"))
b = int(input("Enter number 2:"))
print(f"{a}+{b}={a+b}")
print(f"{a}-{b}={a - b}")
print(f"{a}*{b}={a*b}")
print(f"{a}/{b}={a/b:.2f}")
print(f"{a}%{b}={a%b}")
print(f"{a}**{b}={a**b}")
print(f"{a}//{b}={a//b}")