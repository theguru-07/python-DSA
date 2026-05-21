# list.py - simple Python list demonstrations

def demo_basic_operations():
    fruits = ["apple", "banana", "cherry"]
    print("Initial:", fruits)

    # add
    fruits.append("date")
    print("After append:", fruits)

    # insert
    fruits.insert(1, "blueberry")
    print("After insert at index 1:", fruits)

    # extend
    fruits.extend(["elderberry", "fig"])
    print("After extend:", fruits)

    # remove by value and pop by index
    fruits.remove("banana")
    popped = fruits.pop(2)
    print("After remove and pop (popped={}):".format(popped), fruits)

    # slicing and copying
    slice_example = fruits[1:4]
    copy_example = fruits[:]  # shallow copy
    print("Slice [1:4]:", slice_example)
    print("Shallow copy:", copy_example)

    # modify element
    fruits[0] = "apricot"
    print("After modify index 0:", fruits)

def demo_search_sort():
    nums = [5, 3, 9, 1, 3, 7]
    print("\nNumbers:", nums)

    # count and index
    print("Count of 3:", nums.count(3))
    print("Index of first 3:", nums.index(3))

    # sort and reverse (in-place)
    nums.sort()
    print("Sorted ascending:", nums)
    nums.reverse()
    print("Reversed (descending):", nums)

    # sorted() returns a new list
    original = [4, 2, 8]
    sorted_copy = sorted(original)
    print("Original:", original, "Sorted copy:", sorted_copy)

def demo_iteration_comprehension():
    words = ["python", "is", "great"]
    print("\nWords:", words)

    # iterate with index
    for i, w in enumerate(words):
        print(f"Index {i} -> {w}")

    # list comprehension
    lengths = [len(w) for w in words]
    upper = [w.upper() for w in words if len(w) > 2]
    print("Lengths:", lengths)
    print("Upper (>2 chars):", upper)

def demo_nested_lists():
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    print("\nMatrix:")
    for row in matrix:
        print(row)

    # access element
    print("Element at (1,2):", matrix[1][2])  # zero-based

def demo_mutability_caveat():
    # beware of repeating references
    row = [0] * 3
    board_bad = [row] * 3
    board_bad[0][0] = 1
    print("\nBad board (shared rows):", board_bad)

    # correct way
    board_good = [[0] * 3 for _ in range(3)]
    board_good[0][0] = 1
    print("Good board (independent rows):", board_good)

if __name__ == "__main__":
    demo_basic_operations()
    demo_search_sort()
    demo_iteration_comprehension()
    demo_nested_lists()
    demo_mutability_caveat()