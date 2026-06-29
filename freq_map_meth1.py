nums=[9,9,8,4,1,5,0,1,1,0]
def freq_map(nums):
    freq={}
    for i in range(0,len(nums)):
        if nums[i] in freq:
            freq[nums[i]]+=1
        else:
            freq[nums[i]]=1
    print(freq)
freq_map(nums)