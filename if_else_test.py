#Take a number from the user and check whether it is positive or negative.

num = int(input("enter number"))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zeo")

#Take a number and check whether it is even or odd.

number = int(input("enter number: "))
if number % 2:
    print("Odd number")
else:
    print("Even number")

# Take a number and check whether it is greater than 10 or not.

numb = int(input("enter a number"))
if numb > 10:
    print("Yes ! this is greater then 10.")
else:
    print("This is smaller then 10")

# Take age as input and check whether the person is eligible to vote.

age = int(input("enter your age: "))
if age >= 18:
    print("you are eligible for vote.")
else:
    print("You are not eligible for vote.")

# Take marks as input and check whether the student passed or failed (passing marks = 40).

marks = int(input("Enter your marks."))
if marks >= 40:
    print("Congratulations ! You pass.")
else:
    print("Sorry ! You are fail.")

# Take two numbers and print which one is greater.

number1 = int(input("Enter 1st number:  "))
number2 = int(input("Enter 2nd number:  "))
if number1 > number2:
    print("1st number is greater then 2nd.")
elif number2 > number1:
    print("2nd number is greater then 1st.")
else:
    print("Both numbers are same.")

# Take a number and check whether it is divisible by 5.

value = int(input("enter a number let's check it's dividable from 5 or not. \n"))
if value % 5 == 0:
    print("Yes",value,"is dividable form 5")
else:
    print("sorry",value,"is not dividable form 5.")

# Take a number and check whether it is zero or not.

Posi_num = int(input("enter a number"))
if Posi_num > 0:
    print("This is positive number.")
elif Posi_num < 0:
    print("It's a nagative nubmer.")
else:
    print("You provide as an input Zero")

# Take three numbers and find the largest among them.

num1 = int(input("enter 1st number: "))
num2 = int(input("enter 2nd number: "))
num3 = int(input("enter 3rd number: "))
if (num1 > num2 and num1 > num3):
    print("1st number is greater.")
elif (num2 > num3 and num2 > num1):
    print("2nd number is greater")
else:
    print("3rd number is greater then in all.")

# Take a year as input and check whether it is a leap year.

year = int(input("enter year to check this is leap year or not?  "))
if year % 4 == 0:
    print("This is Leap Year")
else:
    print("This is not leap year.")

# 11. Take marks and assign grade:
#  90 and above → A
#  75 to 89 → B
#  50 to 74 → C
#  Below 50 → Fail

mark = int(input("enter your marks: "))
if mark >= 90:
    print("A")
elif mark >75:
    print("B")
elif mark > 50:
    print("C")
else:
    print("Fail")

# Take a character as input and check whether it is a vowel or consonant.

word = input("Enter any Character: ")
if word.low() in ["a","e","i","o","u"]:
    print("Yes ! it's VOWEL")
else:
    print("It's Consonant")

# Take two numbers and find the smallest among them.

num1 = int(input("enter 1st nubmer: "))
num2 = int(input("enter 2nd number: "))
if num1 < num2:
    print(num1,"is smaller.")
else:
    print(num2,"is smaller.")

# Take a number and check whether it is a multiple of both 3 and 7.

check = int(input("enter a number: "))
if check % 3 ==0  and check % 7 == 0:
    print("Yes it's dividable form 3 and 7 both")
else:
    print("sorry",check,"is not dividable form 3 and 7")

# Create a simple calculator:

# . Take two numbers and an operator (+, -, *, /)
# . Perform operation based on user input.

num1 = int(input("enter 1st number: "))
num2 = int(input("enter 2nd number: "))
oper = input("enter anyone one +, -, *, /  ")

if oper == "+":
    print("Sum: ",num1 + num2)
elif oper == "-":
    print("Subtraction: ",num1 - num2)
elif oper == "*":
    print("Multipication: ",num1 * num2)
elif oper == "/":
    if num2 != 0:
        print("Division: ",num1 / num2)
    else:
        ("Can't divide by zero")
else:
    print("Wrong input")