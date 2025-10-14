
# Also O(N^2), but twice as fast as bubble sort

def selection_sort(list: list):
    for i in range(len(list)):
        lowest_num_index = i
        for j in range(i+1, len(list)):
            if list[j] < list[lowest_num_index]:
                lowest_num_index = j
        if lowest_num_index != i:
            temp = list[i]
            list[i] = list[lowest_num_index]
            list[lowest_num_index] = temp
    return list

list = [4,2,7,1,3]
print(selection_sort(list))