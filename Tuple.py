#Tuple
# Creating a Tuple
numbers = (10, 20, 30, 40, 50)
print("Tuple:", numbers)

# Accessing Elements
print("First Element:", numbers[0])

# Slicing
print("Slicing:", numbers[1:4])

# Finding Length
print("Length:", len(numbers))

# Counting Elements
print("Count:", numbers.count(20))

# Finding Index
print("Index:", numbers.index(30))

# Checking Element
print("Check:", 40 in numbers)

# Looping
print("Tuple Elements:")
for i in numbers:
    print(i)

# Maximum and Minimum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

# Sum
print("Sum:", sum(numbers))
