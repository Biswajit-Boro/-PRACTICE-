# Create a list fruits = ["apple", "banana", "cherry"].

# Print the first fruit.
# Replace "banana" with "orange".
# Print the length of the list.


fruits = ["apple", "banana", "cherry"]
print(fruits[0])
fruits[1] = "orange"
print(fruits)
print(len(fruits))

# Create a list of numbers from 1 to 10.

# Print the first three numbers using slicing.
# Print the last three numbers using slicing.

# numbers = [1,2,3,4,5,6,7,8,9,10]
numbers = [i for i in range(1,11)]
print(numbers)
print(numbers[:3])
print(numbers[-3:])


# Start with numbers = [5, 2, 9, 1, 7] and do the following:

# Sort the list in ascending order.
# Append the number 10 to the list.
# Remove the number 2 from the list.

numbers1 = [5,2,9,1,7]
numbers1.sort()   #numbers.sort() changes the existing list in place. Returns: None. So print(numbers.sort()) prints
print(numbers1)
numbers1.append(10)
print(numbers1)
numbers1.remove(2)
print(numbers1)

# Create a list names = ["Alice", "Bob", "Charlie"] and use the insert() method to add "David" at index 1.
names = ["Alice", "Bob", "Charlie"]
names.insert(1,"David")
print(names)