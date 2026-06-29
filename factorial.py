def func(i):
    if i==1:
        return 1
    return i*func(i-1)
x=func(8)
print(x)