#!/usr/bin/env python3

import sys

argv = sys.argv

if(len(argv) != 2):
    print("none")
else:
    string = input("What was the parameter? ")
    if(string == argv[1]):
        print("Good job!")
    else:
        print("Nope, sorry...")