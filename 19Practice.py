#Q.wite a python program to demostrate basic set operations you'r program should:
#1.convert a list with duplicate element into a set to remove duplicatues.
#2.Find the symetric difference (element that are in either of the lists but not in both ) between two given Number lists usign set operations.
#3.perform a union operation on two defind sets and display the reuslt.
list = [10,20,30,30,10]
print(list)
print(set(list))

#Removee the items that are duplicated in two 
list_1=[7,2,1,4,6]
list_2=[7,8,2,1]
print((set(list_1)^set(list_2)))

#define two sets

set_a = {1,2,3}
set_b = {3,4,5}

#Find the union 
resulte = (set_a).union (set_b)
print(resulte)
