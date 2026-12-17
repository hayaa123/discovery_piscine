#!/usr/bin/env python3

import sys

argv = sys.argv

if(len(argv) != 3):
    print("none")
else:
    num1 = int(argv[1])
    num2 = int(argv[2])
    if(num1 > num2):
        print("he first number must be strictly smaller than the second one.")
    else:
        print(list(range(num1, num2 + 1)))