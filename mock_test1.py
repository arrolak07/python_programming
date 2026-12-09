# EASY LEVEL 

""" 
Day 1–2: Basics, variables and types
1. Create variables for a book title, number of pages, price, and whether you have finished reading it. Print each value
and its data type.
2. Store your first name and last name separately. Print your full name on one line with a space between them, without
typing the full name as a single literal.
3. Create variables for a distance in kilometers and a conversion factor of 0.621371. Calculate and print the distance in
miles.
4. Ask the user for their favorite programming language and the year they started learning it. Print a sentence containing
both answers.
5. Given the string value ' 42 ', remove the surrounding spaces and convert the result to an integer. Print the converted
value and its type.
6. Create three variables holding an integer, a float, and a complex number. Use type() to display each type.
Day 3: Operators
7. A café sells a sandwich for $8 and a drink for $3. Calculate the cost of 4 sandwiches and 2 drinks, then print the total.
8. Given total_minutes = 137, calculate how many whole hours and remaining minutes it represents using // and %.
9. Given a = 17 and b = 5, print the results of addition, subtraction, multiplication, division, floor division, modulus, and
exponentiation.
10. Convert 68 degrees Fahrenheit to Celsius using the formula (F - 32) * 5 / 9. Print the result rounded to one decimal
place.
11. Given two numbers entered by the user, print whether they are equal and whether the first is greater than the
second.
Day 4: Strings
12. Store 'python practice' in a variable. Print it in uppercase, title case, and with the first letter capitalized.
13. Given the string 'data-engineering', print its length, its first character, its last character, and the first four characters.
14. Create a sentence using an f-string with variables for a course name, study duration in days, and daily study hours.
15. Replace every occurrence of 'cat' with 'dog' in the string 'cat videos, cat photos, and cat stories'. Print the new string.
16. Given ' learn python daily ', remove leading and trailing spaces and print the cleaned result between square
brackets so the spaces are easy to notice

"""
# DAY:1-2 SOLUTIONS 
"""

book_title = "The Ramayan"
num_of_pages = 45
price = 450.99
reading = "Not Completed" 
print(type(book_title))
print(type(num_of_pages))
print(type(price))
print(type(reading))

first_name = "Kiara"
last_name = "pari"
print("Full Name:" , first_name + " " + last_name)


distance = int(input("Enter Distance in km: "))
conversion_factor = 0.621371
print(f"Total Distance in miles is {distance * conversion_factor:.2f}")

fav_lang = input("Enter your FAV programming language: ")
year_started = int(input("Enter Year started learning: "))
print(f"My Fav programming langunage is {fav_lang} and I started learning in {year_started}.")

x = " 42 "
print(x.replace(" ","").split())
print(type(int(x)))

a = "Progamming"
b = 53.3
c = 25 
d = 5+7j

print(type(a))
print(type(b))
print(type(c))
print(type(d))

"""

# DAY-3: SOLUTIONS
"""

sandwich = 8
drink = 3 
total_purchase= (4 * sandwich) + (2 * drink)
print(total_purchase)

total_minutes = 137
print("Hours:" , total_minutes // 60)
print("Remaining Minutes:", total_minutes % 60)

a, b = 17, 5
print(f"{a}+{b}={a+b}")
print(f"{a}-{b}={a-b}")
print(f"{a}*{b}={a*b}")
print(f"{a}/{b}={a/b}")
print(f"{a}%{b}={a%b}")
print(f"{a}//{b}={a//b}")
print(f"{a}**{b}={a**b:.2f}")

temp_in_Fah = 68
celsius = ((temp_in_Fah-32)*5)/9
print("Fah to Cel: ", round(celsius,1))

num_1 = int(input("Enter Number 1:"))
num_2 = int(input("Enter Number 2:"))
print(num_1 > num_2)
print(num_1 == num_2)


# DAY-4: SOLUTIONS

var_1 = "python practice"
print(var_1.upper())
print(var_1.lower())
print(var_1.title())
print(var_1.capitalize())

var_2 = "data-engineering"
print(len(var_2))
print(var_2[0])
print(var_2[-1])
print(var_2[0:4])

course_name = "data-engineering"
duration = 30
daily_study_hours = 4
print(f"My {course_name} has a total duration of {duration} days. And i need to study atleast {daily_study_hours} hours.")


var_3 = "cat videos, cat photos and cat stories"
print(var_3.replace("cat", "dog"))

var_4 = "  learn python daily "
print(var_4.replace(" "," ").split())
"""

# MEDIUM LEVEL 
"""
Day 1–2: Basics, variables and types
17. Ask the user for the prices of three items. Convert the inputs to floats and print the subtotal, a 7.5% tax amount, and
the final total, each rounded to two decimal places.
18. Ask for a person's birth year and the current year. Calculate their approximate age, then print a sentence using an
f-string. (Assume their birthday has already occurred this year.)
19. Given a = '25', b = 4, and c = 2.5, convert values where needed and calculate (a + b) * c. Print the result and explain
in a comment why conversion is necessary.
20. Create variables for a product name, quantity, unit price, and discount percentage. Calculate the pre-discount total,
discount amount, and final price, then print a neatly formatted receipt.
21. Use len() and type() on a user-entered string, then print a report showing the text, number of characters, and data
type.
Day 3: Operators
22. Ask the user for a number of seconds. Convert it into whole days, hours, minutes, and remaining seconds using
arithmetic, //, and %. Print each component.
23. Given three exam scores, calculate the average and print whether it is at least 80. Also print whether every score is
at least 50 using comparison and logical operators.
24. Ask the user for a number and print whether it is between 10 and 99 inclusive. Use a single logical expression for
the test.
25. A delivery service charges $4.50 per package plus $1.25 per kilogram. For a package with a user-entered weight
and quantity, calculate the total charge.
26. Without using an if statement, create a Boolean expression that is True only when a number is positive and even.
Test it with at least three values.
Day 4: Strings
27. Ask for a full name with accidental extra spaces at the beginning and end. Clean it, convert it to title case, and print
the cleaned name and character count.
28. Given 'one|two|three|four', split the string on the pipe character and print each resulting part on its own line. Do not
use a loop.
29. Given 'abcdefghij', print the characters at even index positions using slicing. Then print the same string reversed.
30. Create a simple username from a user's first name and birth year: lowercase the name, remove surrounding
spaces, and combine it with the year. Print the result using an f-string.
31. Given the sentence 'Python makes problem solving enjoyable', print the sentence with 'enjoyable' replaced by
'powerful'. Then check whether the updated sentence starts with 'Python' and ends with 'powerful'.


price_1 = float(input("Enter Price 1:"))
price_2 = float(input("Enter Price 2:"))
price_3 = float(input("Enter Price 3:"))
total_price = price_1 + price_2 + price_3
final_price = float(total_price * 7.5 / 100 )
print("Final Purchase Amount: ", round(final_price,2))

birth_year = int(input("Enter Birth Year:"))
current_year = 2026
print(f"Current Age would be {current_year-birth_year}. ")

a = int("25")
b = 4 
c = 2.5
print((a+b)*c)


product_name = input("Enter product name:")
quantity = int(input("Enter quantity:"))
unit_price = float(input("Enter Unit price:"))
total_amount =  quantity * unit_price
print(f"Pre-discount_total for {product_name}: ",total_amount)

discount_percentage = float(input("Enter discount Percentage:"))
discount_amount =  float((discount_percentage/100)*total_amount)
print("Total After discount: ", discount_amount)

final_amount = total_amount - discount_amount
print("Total Final amount: ", final_amount)

str1 = input("Enter a string:")
print(f" {str1} has {len(str1)} characters and is of {type(str1)} type.")


sub1 = float(input("Enter sub 1 marks:"))
sub2 = float(input("Enter sub 2 marks:"))
sub3 = float(input("Enter sub 3 marks:"))
avg_marks = (sub1 + sub2 + sub3)/3
print(avg_marks)
print("Avg greater than 80: ", avg_marks >= 80)
print("all sub are greater than 50: ", sub1>= 50 and sub2>= 50 and sub3>= 50)


number = int(input("Enter Number:"))
print("Between 10 and 99: ", (10<=number<=99))


delievy_rate = 4.5
per_kg = 1.25
user_weight = float(input("Enter weight:"))
quantity = int(input("Enter quantity:"))
total_charge = delievy_rate + (user_weight * per_kg) * quantity
print("Total charge:", total_charge, "$")

num = int(input("Enter any number:"))
print(num>0 and num%2==0)

str1 = "one|two|three|four"
print(str1.split("|"))

str2 = "abcdefghij"
len_str2 = len(str2)

print(str2[0:len_str2:2])
print(str2[::-1])

sen1 = "Python makes problem solving enjoyable"
print(sen1.replace("enjoyable","powerful"))
print(sen1.startswith("Python"))
print(sen1.endswith("powerful"))

"""

# HARD LEVEL

"""
Day 3: Operators
36. A movie theater sells adult tickets for $13.50 and child tickets for $8.25. Ask for each ticket count and a concession
budget. Calculate ticket cost, a 6% ticket tax, and the grand total including concessions. Print whether a $100 gift
card covers the total and how much remains or is missing.
37. Ask for an integer representing a number of days. Convert it into weeks and remaining days. Then calculate the total
hours in that many days and print all results clearly.
38. Create a two-number calculator. Ask for two numbers and print results for +, -, *, /, //, and %. For this exercise, make
sure your program does not attempt division or modulus if the second number is zero; use an expression-based
check and a clear message rather than adding conditionals.
39. Given a four-digit integer supplied by the user, use arithmetic operators to calculate the sum of its digits without
converting it to a string. Assume the input is between 1000 and 9999.
Day 4: Strings
40. Create a text inspection program. Ask for a sentence and print its length, lowercase and uppercase forms, first and
last characters, first five characters, last five characters, and reversed version. Handle an empty sentence without
causing an index error; use a conditional expression or a simple if statement only if you have studied it.
41. Ask for a full name in the format 'first middle last'. Clean surrounding spaces, split it into parts, and print the first
name, last name, and initials. Assume exactly three name parts are provided.
42. Create a simple masked-email display. Ask for an email address such as 'alexandra@example.com'. Use string
methods and slicing to show only the first two characters of the username, followed by asterisks, while keeping the
domain visible. Assume the input contains one @ symbol and a non-empty username.
43. Given the phrase ' Data ENGINEERING is exciting! ', clean it, normalize it to lowercase, replace 'exciting' with
'rewarding', and print: the cleaned phrase, its character count, whether it contains 'engineering', and the phrase
reversed.
44. Generate a formatted trip summary from variables for destination, number of nights, hotel cost per night, and activity
budget. Calculate the hotel subtotal and overall budget, then print a multi-line summary using an f-string. Display
currency to two decimal places.


adult_tickets, child_ticket = 13.5, 8.25
num_of_adults = int(input("Enter number of adults:"))
num_of_childs = int(input("Enter number of children:"))
ticket_tax = 0.06
gift_card_amount = 100

ticket_cost =(num_of_adults * adult_tickets) + (num_of_childs * child_ticket)
grand_total = ticket_cost + ticket_tax
print("Grand total:", grand_total)

after_GC = gift_card_amount - grand_total
print(f"No need to pay, remaining balance in Gift card is {after_GC} ", after_GC >= 0 )
print(f"need to pay, remaining amount is {after_GC}", after_GC < 0)

      
num_of_days = int(input("Enter num of days"))
print("Weeks:", num_of_days//7)
print("Remaining days:", num_of_days%7)
print("total hours:", num_of_days*24)
"""

four_digit_num = int(input("Enter 4 digit num:"))
digit_1 = int(four_digit_num // 1000)
four_digit_num = int(four_digit_num % 1000)
print(digit_1)
digit_2 = int(four_digit_num // 100)
four_digit_num = int(four_digit_num % 100)
print(digit_2)
digit_3 = int(four_digit_num // 10)
four_digit_num = int(four_digit_num % 10)
print(digit_3)
digit_4 = int(four_digit_num // 1)
four_digit_num = int(four_digit_num % 1)
print(digit_4)
sum_of_digits = digit_1 + digit_2 + digit_3 + digit_4
print(sum_of_digits)


sen = "Python is Easy and fast."
print(sen.lower())
print(sen.upper())
print(sen[0])
print(sen[-1])
print(len(sen))
print(sen[0:4])
print(sen[-5:-1])
print(sen[::-1])


email = input("enter email:")
first_letters = email[:2]
email_len= len(email)
print(first_letters + "*" * (email_len - 2))


