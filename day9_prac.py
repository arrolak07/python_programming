"""
Get user input using input(“Enter your age: ”). 
If user is 18 or older, give feedback: You are old enough to drive. 
If below 18 give feedback to wait for the missing amount of years. Output:
Enter your age: 30
You are old enough to learn to drive.
Output:
Enter your age: 15
You need 3 more years to learn to drive.

age = int(input("Enter Your Age: "))
missing_yrs = int(18 - age)
if age >= 18:
    print("You are old enough to drive.")
else:
    print(f"You have to wait for {missing_yrs} amount of years.")

Compare the values of my_age and your_age using if … else. 
Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. 
You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, 
and a custom text if my_age = your_age. 
Output:
Enter your age: 30
You are 5 years older than me.

my_age = 25
age = int(input("Enter Your age:"))
if my_age == age:
    print("We are of same age.")
elif my_age > age:
    age_diff = my_age - age
    print(f"I am older than you by {age_diff}.")
else: 
    age_diff = age - my_age
    print(f"You are older than me by {age_diff}.")

Get two numbers from the user using input prompt. 
If a is greater than b return a is greater than b, 
if a is less b return a is smaller than b, else a is equal to b. 
Output:   
Enter number one: 4
Enter number two: 3
4 is greater than 3

num1 = input("Enter number one:")
num2 = input("Enter number two:")
if num1 > num2:
    print(f"{num1} is greater than {num2}.")
elif num1 < num2:
    print(f"{num1} is less than {num2}.")
else: 
    print("Both the numbers are same.")

Write a code which gives grade to students according to theirs scores:
```sh
90-100, A
80-89, B
70-79, C
60-69, D
0-59, F
```

grade = int(input("Enter the Marks:"))
if grade > 90 and grade <= 100:
    print("A Grade")
elif grade >= 80 and grade < 89:
    print("B Grade")
elif grade >= 70 and grade < 79:
    print("C Grade")
elif grade >= 60 and grade < 69:
    print("D Grade")
elif grade > 0 and grade <= 59:
    print("F Grade")

 3. Get the month from user input then check if the season is Autumn, Winter, Spring or Summer. 
 If the user input is: September, October or November, the season is Autumn. 
 December, January or February, the season is Winter. 
 March, April or May, the season is Spring 
 June, July or August, the season is Summer  



"""

month = (input("Enter the month: ")).strip().lower()
if month in ["september", "october" , "november"]:
    print("The season is Autumn.")
elif month in ["december" ,"january" ,"february"]:
    print("The season is Winter.")
elif month in ["march","april", "may"]:
    print("The season is Spring.")
else:
    print("The season is Summer.")
