"""age = 18

if age >= 18:
    print ("You are an adult")
else:
    print ("YOu are a minor")"""

#Exercise 1 – Number Analyzer
"""Num = int(input("Enter a Number:"))

if Num > 0:
    print ("This is a Positive number")
elif Num == 0:
    print ("The number entered is Zero")
else:
    print ("This is a Nagative number")"""
    
#Exercise 2 – Grade Evaluator
"""Socre = int(input("Please enter your Score (0 - 100) to find out your grade: "))

if Socre >= 90 and Socre <= 100:
    print ("A")
elif Socre >= 80 and Socre <= 89:
    print ("B")
elif Socre >= 70 and Socre <= 79:
    print ("C")
elif Socre >= 60 and Socre <= 69:
    print ("D")
elif Socre >= 0 and Socre <= 59:
    print ("F")
else:
    print("Invalid score")"""
    

#Exercise 3 – Password Strength Checker
password = input("Enter your password: ")

has_number = False

for char in password:
    if char.isdigit():
        has_number = True
        break

if len(password) < 6:
    print("Weak password")
elif 6 <= len(password) <= 10:
    if has_number:
        print("Medium password (contains number)")
    else:
        print("Medium password (no number included)")
else:
    if has_number:
        print("Strong password (contains number)")
    else:
        print("Strong password (no number included)")


