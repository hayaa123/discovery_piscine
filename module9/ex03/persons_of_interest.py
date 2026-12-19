#!/usr/bin/env python3

def famous_births(women_scientists):
    sorted_dict = sorted(women_scientists.items(), key = lambda x:x[1]["date_of_birth"])
    for iter in sorted_dict:
        print(iter[1]["name"] + " is a great scientist born in " + iter[1]["date_of_birth"])

women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}
famous_births(women_scientists)