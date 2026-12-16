#!/usr/bin/env python3

import sys

argv = sys.argv

if(len(argv) == 1):
    print("none")
else:
    for item in argv[1:]:
        if(item.find("ism") == -1):
            print(f"{item}ism")