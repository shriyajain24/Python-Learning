numbers = list(map(int,input("Enter list element :").split()))
print("Original List:",numbers)

# 1. insert()
index = int(input("Enter index to insert :"))
value = int(input("Enter value to insert :"))
numbers.insert(index,value)
print("After insert :", numbers)

# 2. remove()
value = int(input("Enter value to remove :"))
if value in numbers:
    numbers.remove(value)
    print("After remove :", numbers)
else:
    print("Value not found")
    
# 3. append()
value = int(input("Enter value to append :"))
numbers.append(value)
print("After append :", numbers)

# 4. len()
print("Length of list :", len(numbers))

# 5. pop()
numbers.pop()
print("After pop :", numbers)

# 6. clear()
numbers.clear()
print("After clear : ", numbers)

