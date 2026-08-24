def selection_sort(my_list):

    for index in range(len(my_list)):
        smallest_index = index

        for next_index in range(index +1, len(my_list)):
            if my_list[next_index] < my_list[smallest_index]:
                smallest_index = next_index
        
        if smallest_index != index:
            my_list[index], my_list[smallest_index] = my_list[smallest_index], my_list[index]

    return my_list