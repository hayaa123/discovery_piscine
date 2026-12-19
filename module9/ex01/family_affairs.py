#!/usr/bin/env python3

def find_the_redheads(dupont_family):
    filtered = {k:v for k, v in dupont_family.items() if v == "red"}
    return list(filtered.keys())

dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}
print(find_the_redheads(dupont_family))