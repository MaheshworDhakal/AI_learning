
# List Methods

my_list = [1, 2, 3, 45]

my_list.append(4)          # adding a new value at the end
print(my_list)

my_list.extend([5, 6, 7])  # adding multiple values at the end
print(my_list)

my_list.insert(2, 100)     # adding a value at a particular index
print(my_list)

my_list.remove(100)        # removing the specified value (first occurrence)
print(my_list)

my_list.pop(1)             # removing the value at a particular index
print(my_list)

my_list.pop()              # removing the last element if index is not given
print(my_list)

my_list.sort()             # arranging the elements in ascending order
print(my_list)

my_list.sort(reverse=True) # arranging the elements in descending order
print(my_list)

my_list.reverse()          # reversing the current order of elements
print(my_list)

print(my_list.index(3))    # finding the index position of a value

my_list.append(3)          # adding duplicate value to demonstrate count
print(my_list.count(3))    # counting how many times a value occurs

new_list = my_list.copy()  # creating a copy of the original list
print(new_list)

my_list.clear()            # removing all elements from the list
print(my_list)

print(type(my_list))       # checking the data type of the list
