#!/usr/bin/env python3

num1 = 0
num2 = 0

while(num1 <= 10):
    print(f"Table of {num1}: ", end="")
    num2 = 0;
    while(num2 <= 10):
        print(f"{num1 * num2}", end="")
        if(num2 != 10):
            print(" ", end="")
        num2+=1
    print()
    num1+=1