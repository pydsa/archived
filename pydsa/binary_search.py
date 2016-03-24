def binary_search(items_list, item):

    """
    Searches the list 'items_list' for an item 'item' using binary search algorithm

    >>> from pydsa import binary_search
    >>> a = [1, 2, 7, 9, 10, 33, 56, 70, 99]
    >>> binary_search(a, 9)
    3
    >>> binary_search(a, 13)
    -1

    """

    found = False
    index = -1	#element not found
    first_item = 0
    last_item = len(items_list) - 1

    while first_item <= last_item and not found:
        midpoint = (first_item + last_item) // 2

        if items_list[midpoint] == item:
            found = True
            index = items_list.index(item)

        else:
            if item < items_list[midpoint]:
                last_item = midpoint - 1
            else:
                first_item = midpoint + 1

    return index	#change to "return found" if only boolean required