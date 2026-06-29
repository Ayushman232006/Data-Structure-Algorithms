nums=[7,8,0,0,2,3,5,5,8,8]
def hash_map(nums):
    hash_map={}
    n=len(nums)
    for i in range(0,n):
        hash_map[nums[i]]=hash_map.get(nums[i],0)+1
    print(hash_map)
hash_map(nums)