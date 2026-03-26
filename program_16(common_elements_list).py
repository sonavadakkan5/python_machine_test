def common_elements(list1, list2):

    result = []
    
    for item in list1:

        if item in list2 and item not in result:

            result.append(item)
    
    return result

l1 = [1, 2, 3, 4]

l2 = [3, 4, 5, 6]

print(common_elements(l1, l2))

