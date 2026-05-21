# set_methods.py

# 1. add()
s = {1, 2, 3}
s.add(4)
print("1. add() ->", s)  # {1, 2, 3, 4}

# 2. update()
s.update([5, 6])
print("2. update() ->", s)  # {1, 2, 3, 4, 5, 6}

# 3. remove()
s.remove(3)
print("3. remove() ->", s)  # {1, 2, 4, 5, 6}

# 4. discard()
s.discard(1)  # no error even if element not present
print("4. discard() ->", s)  # {2, 4, 5, 6}

# 5. pop()
val = s.pop()
print("5. pop() -> removed:", val, " | remaining:", s)

# 6. clear()
s.clear()
print("6. clear() ->", s)  # set()

# Reset for next methods
a = {1, 2, 3}
b = {3, 4, 5}

# 7. copy() 
s1 = {10, 20, 30}
s2 = s1.copy()
print("7. copy() ->", s2)  # {10, 20, 30}

# 8. union()
print("8. union() ->", a.union(b))  # {1, 2, 3, 4, 5}
print("   using | ->", a | b)       # {1, 2, 3, 4, 5}

# 9. intersection()
print("9. intersection() ->", a.intersection(b))  # {3}
print("   using & ->", a & b)                    # {3}

# 10. difference()
print("10. difference() ->", a.difference(b))  # {1, 2}
print("    using - ->", a - b)                 # {1, 2}

# 11. symmetric_difference() it does not include common elements
print("11. symmetric_difference() ->", a.symmetric_difference(b))  # {1, 2, 4, 5}
print("    using ^ ->", a ^ b)                                     # {1, 2, 4, 5}

# 12. issubset() it checks if all elements of a set are in another set
print("12. issubset() ->", {1, 2}.issubset(a))  # True

# 13. issuperset() it checks if a set contains all elements of another set
print("13. issuperset() ->", a.issuperset({1, 2}))  # True

# 14. isdisjoint()
print("14. isdisjoint() ->", {1, 2}.isdisjoint({3, 4}))  # True

# 15. length
print("15. length ->", len(s))  # 3