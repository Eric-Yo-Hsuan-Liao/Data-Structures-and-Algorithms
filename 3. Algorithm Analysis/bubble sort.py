
# bubble sort has an efficiency of O(N^2), also known as quadratic time

def bubble_sort(a_list: list):
    unsorted_until_index = len(a_list) - 1
    sorted = False
    while not sorted:
        sorted = True
        for i in range(unsorted_until_index):
            if a_list[i] > a_list[i + 1]:
                sorted = False
                a_list[i], a_list[i + 1] = a_list[i + 1], a_list[i]
        unsorted_until_index = unsorted_until_index - 1

a_list = [65,55,45,35,25,15,5]
bubble_sort(a_list)
print(a_list)
