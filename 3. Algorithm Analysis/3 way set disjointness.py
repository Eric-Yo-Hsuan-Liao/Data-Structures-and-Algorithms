
# This is O(n^3)
def disjoint1(A, B, C):
    # return true if there is no element common to all three lists
    for a in A:
        for b in B:
            for c in C:
                if a == b == c:
                    return False
    return True

A1 = [1,2,3]
B1 = [3,4,5]
C1 = [3,7,8]
print(disjoint1(A1,B1,C1))

# This is O(n^2), the improved solution
def disjoint2(A, B, C):
    for a in A:
        for b in B:
            if a == b:      # only check C if we found a match from A and B
                for c in C:
                    if a == c:
                        return False
    return True
A2 = [1,2,3]
B2 = [3,4,5]
C2 = [3,7,8]
print(disjoint2(A2,B2,C2))
