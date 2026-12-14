#conditional statements
#if statement

a = int(input("Enter a number: "))
if a % 2 == 0:
    print("Even Number")
print(" odd number") 

#if-else statement

a = int(input("Enter a number: "))
if a > 0:
    print("Positive Number")
else:
    print("Negative or Zero")

#if-elif-else

a = int(input("Enter a number: "))
if a > 0:
    print("Positive")
elif a < 0:
    print("Negative")
else:
    print("Zero")
