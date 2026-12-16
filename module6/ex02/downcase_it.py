#!/usr/bin/env python3

import sys

argv = sys.argv

if(len(argv) != 2):
    print("none")
else:
    print(argv[1].lower())