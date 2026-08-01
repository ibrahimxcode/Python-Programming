#create a set
numbers={1,2,3,4,5,}
print("Original set")
print(numbers)#Duplicates are automatically removed

numbers.add(6)
print("\nAfter adding 6:")
print(numbers)

numbers.remove(2)
print("\nAfter remveing 2:")
print(numbers)

print("\nLength is")
print(len(numbers))
print("\nMaximum no is")
print(max(numbers))
print("\nMinimun no is")
print(min(numbers))
print("\nSum is ")
print(sum(numbers))
print("\nSorted list is:")
print(sorted(numbers))

#Another set
evennumber={2,4,6,8}
print("\nUnion")
print(numbers | evennumber)
print("\nIntersection:")
print(numbers & evennumber)
print("\nDifference:")
print(numbers - evennumber)

#Dictionary operation
student={"id":101,"name":"Rahul","age":22}
print(student["name"])
print(student["age"])

#1.Adding one element(using assignment)
student["name"]="Amit"
print(student)

#2.update()-Adding or modifying MULTIPLE elements
student={"name":"Amit"}
student.update({"age":25,"city":"pune"})
print(student)

#looping through dictionay
for key in student:
    print(key,student[key])

print(len(student))
print(sorted(student))

#remove all Elements
student.clear()
print(student)

      
