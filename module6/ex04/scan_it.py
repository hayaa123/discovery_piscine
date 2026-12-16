#!/usr/bin/env python3

import sys

argv = sys.argv

if(len(argv) != 3):
    print("none")
else:
    count = argv[2].count(argv[1])
    if(count == 0):
        print("none")
    else:
        print(count)