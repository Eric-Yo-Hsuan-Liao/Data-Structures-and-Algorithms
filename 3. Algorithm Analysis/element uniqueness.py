

# method 1 is O(n^2) 
def unique1(S):
    # return true if there are no duplicate elements in sequence S
    for j in range(len(S)):
        for k in range(j + 1, len(S)):
            if S[j] == S[k]:
                return False
    return True

nums1 = [1,2,3,3]
print(unique1(nums1))

# method 2 uses sorting and is O(n log n)
def unique2(S):
    # return true if there are no duplicate elements in sequence S
    temp = sorted(S)
    for j in range(1, len(temp)):
        if S[j - 1] == S[j]:
            return False
    return True

nums2 = [1,2,3,3]
print(unique2(nums2))
# next up is 3.4 pg 159