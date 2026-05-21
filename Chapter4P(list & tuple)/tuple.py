# Tuple Functions Demonstration

# Creating a tuple
t = (10, 20, 30, 20, 40)

print("Tuple:", t)

# 1. len() - Length of tuple
print("Length of tuple:", len(t))

# 2. max() - Maximum element
print("Maximum element:", max(t))

# 3. min() - Minimum element
print("Minimum element:", min(t))

# 4. sum() - Sum of elements
print("Sum of elements:", sum(t))

# 5. tuple() - Convert list to tuple
lst = [1, 2, 3, 4]
t_from_list = tuple(lst)
print("Tuple from list:", t_from_list)

# 6. count() - Count occurrences of an element
print("Count of 20 in tuple:", t.count(20))

# 7. index() - Index of first occurrence of an element
print("Index of 30 in tuple:", t.index(30))
