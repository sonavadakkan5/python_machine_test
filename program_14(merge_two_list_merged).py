def merge_lists(list1, list2):

    merged = list1 + list2  

    merged = list(set(merged))  

    return merged

l1 = [1, 2, 3, 4]

l2 = [3, 4, 5, 6]

print(merge_lists(l1, l2))