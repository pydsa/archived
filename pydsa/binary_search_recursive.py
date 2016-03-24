"""
    Binary Search
    Time Complexity:    Average - O(logn)
                        Best - O(1)
                        Worst - O(1)
    Return value:   Index where element exists
                    -1 if element not found
    Input parameters: [items_list(List from which to search for item),
                        item(Item to search for)]
"""

def binary_search_recursive(items_list, item):
    """
        Searches for an element recursively using binary Searches
        0-indexed
        >>> from pydsa import binary_search_recursive
        >>> a = [3, 4, 2, 1, 12, 9]
        >>> binary_search_recursive(a, 12)
        4
        >>> binary_search_recursive(a, 0)
        -1
    """
    return binary_search_internal(items_list, item, 0, len(items_list)-1)

def binary_search_internal(items_list, item, first_ptr, last_ptr):
    if last_ptr < first_ptr:
        return -1 # element not found. 
    else:
        mid_ptr = first_ptr + ((last_ptr - first_ptr) // 2)
        if item == items_list[mid_ptr]:
            return mid_ptr
        elif item < items_list[mid_ptr]:
            return binary_search_internal(items_list, item, first_ptr, mid_ptr - 1)
        else: # item > items_list[mid_ptr] 
            return binary_search_internal(items_list, item, mid_ptr + 1, last_ptr)

