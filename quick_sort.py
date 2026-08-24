def quick_sort(my_list):
    if len(my_list) == 0 or len(my_list) == 1:
        return my_list

    pivot = my_list[0]
    less = []
    equal = []
    greater = []
    
    for item in my_list:
        if item < pivot:
            less.append(item)
        elif item > pivot:
            greater.append(item)
        elif item == pivot:
            equal.append(item)
    
    less = quick_sort(less)
    greater = quick_sort(greater)

    sorted_list = less + equal + greater
    return sorted_list