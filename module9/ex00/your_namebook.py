#!/usr/bin/env python3

def array_of_names(persons):
    return [key.capitalize() + " " + persons[key].capitalize() for key in persons.keys()]

persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}
print(array_of_names(persons))