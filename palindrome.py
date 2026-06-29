num=int(input("Enter a number to check: "))
temp=num
rev=0
while(num>0):
    rev=num%10+rev*10
    num=num//10
if(temp==rev):
    print(f"{temp} is a palindrome number")
else:
    print(f"{temp} is not a palindrome number")