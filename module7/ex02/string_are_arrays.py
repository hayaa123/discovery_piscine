#!/usr/bin/env python3

import sys

argv = sys.argv

count = 0
if(len(argv) != 2):
    print("none")
else:
    count = argv[1].count("z")
    if(count):
        print("z"*count)
    else:
        print("none")