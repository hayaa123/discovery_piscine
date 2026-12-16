#!/usr/bin/env python3

import sys

argv = sys.argv

if(len(argv) < 3):
    print("none")
else:
    for item in argv[1:][::-1]:
        print(item)
