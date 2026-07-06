# In this program We're going to Find Max number between three number's
#First we Take to Three Number's from user

Num1 = int(input("Enter Number1:-"))
Num2 = int(input("Enter Number2:-"))
Num3 = int(input("Enter Number3:-"))

# here we check which number is max
if(Num1>Num3):
    print(f"{Num1} is Max")
elif(Num2>Num3):
    print(f"{Num2} is Max")
else:
    print(f"{Num3} is Max")