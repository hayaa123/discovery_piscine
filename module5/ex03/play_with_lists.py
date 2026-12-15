#!/usr/bin/env python3

my_list = [2, 8, 9, 48, 8, 22, -12, 2]
new_list = []

for num in my_list:
    if(num > 5):
        new_list.append(num + 2)

print(my_list)
print(set(new_list))