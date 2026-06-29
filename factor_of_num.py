from math import sqrt
def factors_of_num(num):
    factors=[]
    for i in range(1,int(sqrt(num)+1)):
        if i%num==0:
            factors.append(i)
    print(factors)
factors_of_num(36)
