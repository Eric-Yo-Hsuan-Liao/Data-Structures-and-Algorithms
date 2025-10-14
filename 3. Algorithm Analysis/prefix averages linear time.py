
# This is the O(n), faster than the quadratic time
def prefix_average3(nums: list):
    n = len(nums)
    partial_avgs = [0] * n
    total = 0
    for j in range(n):
        total += nums[j]
        partial_avgs[j] = total / (j+1)
    return partial_avgs


nums = [1,2,3,4]
print(prefix_average3(nums))