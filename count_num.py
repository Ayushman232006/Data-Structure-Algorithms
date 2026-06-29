# num=int(input("Enter a number: "))
# count=0
# while(num>0):
#     count+=1
#     num=num//10
# print(f"The number of digits in the number is: {count}")
from math import log10
num=int(input("enter a number: "))
count=int(log10(num)+1)
print(f"The number of digits in the number is: {count}")