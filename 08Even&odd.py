# In this Program We're Find out is the number is Even or Odd
#condition's:-
#If The Number is Divisible by 2 Then the number is Even
#If The Number Not Divisible by 2 Then the Number is Odd

# Formula :- Number % 2 == 0

# First we Take a Number from User
Number = int(input("Enter an Number :-"))

#Now we place two condition
if (Number % 2 == 0):
    print("Number is Even !")
else:
    print("Number is Odd")