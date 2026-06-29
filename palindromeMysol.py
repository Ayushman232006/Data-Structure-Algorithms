def palindrome(s,left,right):
    if left>=right:
        return True
    elif s[left]!=s[right]:
        return False
    return palindrome(s,left+1,right-1)
s=input("Enter a string to check wheather it is palindrome or not: ")
x=palindrome(s,0,len(s)-1)
print(x)

        