def linear_search(List, item):
    """
    Find the element in using linear search
    >>> from pydsa import linear_search
    >>> List = [3, 4, 6, 8, 12, 15, 26]
    >>> item = 4
    >>> linear_search(List, item)
    >>> 1

    """
    index = 0
    while index < len(List):
        if List[index] == item:
            return index
        else:
            index = index + 1
    return None
