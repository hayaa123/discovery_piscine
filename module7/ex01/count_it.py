#!/usr/bin/env python3

import sys

argv = sys.argv

counter = {}

if(len(argv) == 1):
    print("none")
else:
    print(f"parameters: {len(argv) - 1}")
    for item in argv[1::]:
        print(f"{item}: {len(item)}")