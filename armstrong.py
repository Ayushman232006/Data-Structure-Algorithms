def armstrong(num):
    count=len(str(num))
    total=0
    temp=num
    while num>0:
        ld=num%10
        total=total+(ld**count)

        num=num//10
    if temp == total:
        print(f"{total} is an armstrong number")
    else:
        print(f"{temp} is not an armstrong number.")
armstrong(371)