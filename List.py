#list
# Creating a List
numbers = [10, 20, 30, 40, 50]
print("List:", numbers)

# Accessing Elements
print("First Element:", numbers[0])

# Adding Element
numbers.append(60)
print("After Append:", numbers)

# Inserting Element
numbers.insert(1, 15)
print("After Insert:", numbers)

# Removing Element
numbers.remove(30)
print("After Remove:", numbers)

# Pop Element
numbers.pop()
print("After Pop:", numbers)

# Updating Element
numbers[0] = 100
print("After Update:", numbers)

# Sorting
numbers.sort()
print("After Sort:", numbers)

# Reversing
numbers.reverse()
print("After Reverse:", numbers)

# Finding Length
print("Length:", len(numbers))
