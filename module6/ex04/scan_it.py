#!/usr/bin/env python3

import sys
import re
argv = sys.argv

if(len(argv) != 3):
    print("none")
else:
    found = re.findall(argv[1], argv[2])
    count = len(found)
    if(count == 0):
        print("none")
    else:
        print(count)