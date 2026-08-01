# tuple elements operations

a=('Apple','banana')
print(a)

b=(10,20,30,40)
print(b)

c=tuple('python')
print(c)

#accessing tuple elements
tup = tuple('python')
print(tup[0])
print()

#slicing
print(tup[1:4])
print(tup[:3])
print(tup[2:6])
print(tup[1:])
print(tup[::-1])

#remove elements
print(tup[1:])
#remove tuple
print(tup[::-1])

#concatenation of tuples
tup1=(1,2,3)
tup2=('A','B','C')
result=tup1+tup2
print(result)

#tuple unpacking
info=('Sahil',20,'Engineer')
name,age,profession =info
print(name)
print(age)
print(profession)

#Deleting a Tuple
"""since tuple are immutable , individual elements cannot be delted. However the entire tuple can be deleted using the del statment"""
tupe=(5,10,15,20)
del tup
#print(tup)# if we remove this # it will give as error

#iterating over a tuple
fruits=('apple','banana','cherry')
for i in fruits:
    print(i)
