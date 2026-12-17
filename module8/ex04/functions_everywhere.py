#!/usr/bin/env python3

import sys

argv = sys.argv

def shrink(arg):
    print(arg[:8])

def enlarge(arg):
    arg = arg + "Z" * (8 - len(arg))
    print(arg)

if(len(argv) == 1):
    print("none")
else:
    for arg in argv[1::]:
        if(len(arg) > 8):
            shrink(arg)
        else:
            enlarge(arg)

