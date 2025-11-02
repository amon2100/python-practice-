# List Operations

# Nested List
nested_list = [[1, 2], [3, 4], [5, 6]]
print("Nested List:", nested_list)

# Length
print("Length of list:", len(nested_list))

# Concatenation
list1 = [1, 2, 3]
list2 = [4, 5, 6]
print("Concatenation:", list1 + list2)

# Membership
print("Is 2 in list1?", 2 in list1)

# Iteration
print("Iterating through list2:")
for item in list2:
    print(item, end=" ")
print()

# Indexing and Slicing
numbers = [10, 20, 30, 40, 50]
print("First element:", numbers[0])
print("Last element:", numbers[-1])
print("Slicing (2nd to 4th):", numbers[1:4])
