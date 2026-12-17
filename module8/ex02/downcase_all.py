#!/usr/bin/env python3
import sys

argv = sys.argv

def downcase_it(string:str):
    return string.lower()

if(len(argv) == 1):
    print("none")
else:
    for arg in argv[1::]:
        print(downcase_it(arg))