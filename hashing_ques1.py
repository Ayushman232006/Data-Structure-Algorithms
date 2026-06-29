#constraint: 
n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,67,2]
def brute_force(n,m):
    for num in m:
        count=0
        for i in range(0,len(n)):
            if num==n[i]:
                count+=1
        print(count)
def hash_list(n,m):
    hash_list=[0]*11
    for num in n:
        hash_list[num]+=1
    for num in m:
        if num<0 or num>=len(hash_list):
            print(0)
        else:
            print(hash_list[num])
def dict_method(n,m):
    freq_map={}
    for num in n:
        if num in freq_map:
            freq_map[num]+=1
        else:
            freq_map[num]=1
    for num in m:
        if num in freq_map:
            print(freq_map[num])
        else:
            print(0)


