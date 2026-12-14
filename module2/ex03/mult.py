#!/usr/bin/env python3

number1 = input("Enter the first number:\n")
number2 = input("Enter the second number:\n")

multi = int(number1) * int(number2)

print(f"{number1} x {number2} = {multi}")
if(multi > 0):
    print("The result is positive.")
if(multi < 0):
    print("The result is negative.")
if(multi == 0):
    print("The result is positive and negative.")
print()