#print Decreasing Trangle
"""""
* * * * *
* * * *
* * *
* * 
* 
"""""
n=6
for i in range(n, 0, -1):
    for j in range(i):# here we increment 
        print("*", end=" ")
    print()
