#Write a python program to factorial of given
#number entered by the user.

num = (int(input("Enter a number:-")))
fact = 1
if num == 0:
    print("The Factorial of 0 is 1")
else:
    #from 1 to num (incluusive)
    for i in range (1, num +1):
        fact *= i
        print(f"factorial of {num}\{fact}")