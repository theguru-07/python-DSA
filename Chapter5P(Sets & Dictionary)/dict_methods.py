# dictionary_methods.py

# Sample dictionary
my_dict = {"name": "Malhar", "age": 22}

print("1. get()")
print(my_dict.get("name"))          # Malhar
print(my_dict.get("gender", "N/A")) # N/A
print()

print("2. keys()")
print(my_dict.keys())               # dict_keys(['name', 'age'])
print()

print("3. values()")
print(my_dict.values())             # dict_values(['Malhar', 22])
print()

print("4. items()")
print(my_dict.items())              # dict_items([('name', 'Malhar'), ('age', 22)])
print()

print("5. update()")
my_dict.update({"city": "Bhubaneswar"})
print(my_dict)                      # {'name': 'Malhar', 'age': 23, 'city': 'Bhubaneswar'}
print()

print("6. pop()")
print(my_dict.pop("city"))          # Bhubaneswar
print(my_dict)                      # {'name': 'Malhar', 'age': 23}
print()

print("7. popitem()")
print(my_dict.popitem())            # ('age', 23)
print(my_dict)                      # {'name': 'Malhar'}
print()

print("8. clear()")
my_dict.clear()
print(my_dict)                      # {}
print()

print("9. copy()")
new_dict = {"a": 1, "b": 2}
copy_dict = new_dict.copy()
print(copy_dict)                    # {'a': 1, 'b': 2}
print()

print("10. setdefault()")
my_dict = {"name": "Malhar"}
my_dict.setdefault("age", 22)
print(my_dict)                      # {'name': 'Malhar', 'age': 22}

print("11. len()")
print(len(my_dict))                 # length of the dictionary