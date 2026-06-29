def func(nums, left, right):
    if left >= right:
        return
    nums[left], nums[right] = nums[right], nums[left]
    func(nums, left + 1, right - 1)

def reverse(arr, l, r):
    func(arr, l, r)
    return arr

print(reverse([10, 2, 65, 3, 25], 0, 3))
