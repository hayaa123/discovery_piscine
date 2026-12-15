#!/usr/bin/env python3

my_list = [2, 8, 9, 48, 8, 22, -12, 2]
new_list = []

for num in my_list:
    new_list.append(num + 2)

print(f"Original list: {my_list}")
print(f"New list: {new_list}")