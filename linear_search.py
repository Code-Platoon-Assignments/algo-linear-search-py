"""Module for linear search and global search"""
def linear_search(value_to_find, array_to_search_through):
    """function to search linearly and return index of value if found
    """
    for i in range(len(array_to_search_through)):
        if array_to_search_through[i] ==value_to_find:
            return i
    return None

def linear_search_global(value_to_find, array_to_search_through):
    """function to return indices of value if found in array"""
    indices_of_value =[]
    for i in range(len(array_to_search_through)):
        if array_to_search_through[i] == value_to_find:
            indices_of_value.append(i)
    return indices_of_value

print(linear_search(2, [1,2,3]))