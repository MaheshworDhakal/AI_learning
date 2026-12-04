
# Python List Methods Using Strings

fruits = ["banana", "apple", "mango", "orange"]

print("Original List:", fruits)


# 1. append()
fruits.append("grapes")       # adding a new fruit at the end
print("After append:", fruits)


# 2. extend()
fruits.extend(["litchi", "papaya"])  # adding multiple fruits at the end
print("After extend:", fruits)


# 3. insert()
fruits.insert(2, "kiwi")      # adding kiwi at index 2
print("After insert:", fruits)


# 4. remove()
fruits.remove("apple")        # removing the specified fruit
print("After remove:", fruits)


# 5. pop()
fruits.pop(1)                 # removing the fruit at index 1
print("After pop:", fruits)


# 6. sort()
fruits.sort()                 # arranging fruits in ascending alphabetical order
print("Ascending order:", fruits)


# 7. sort(reverse=True)
fruits.sort(reverse=True)     # arranging fruits in descending alphabetical order
print("Descending order:", fruits)


# 8. reverse()
fruits.reverse()              # reversing the current order of fruits
print("After reverse:", fruits)


# 9. index()
print("Index of mango:", fruits.index("mango"))  # finding the index of mango


# 10. count()
fruits.append("mango")        # adding mango again to demonstrate duplicate values
print("Mango count:", fruits.count("mango"))     # counting mango occurrences


# 11. copy()
new_fruits = fruits.copy()    # creating a copy of the original list
print("Copied List:", new_fruits)


# 12. clear()
fruits.clear()                # removing all elements from the original list
print("After clear:", fruits)


# 13. type()
print("Data type:", type(fruits))  # checking the data type of the list
