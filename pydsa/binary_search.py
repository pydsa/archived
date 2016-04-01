def binary_search(List, item):
    """
    Find item using Binary Search Algorithm
    Return index if found item in List
    >>> from pydsa import binary_search
    >>> List = [2, 3, 5, 6, 7, 8]
    >>> item = 5
    >>> binary_search(List, item) 
    2
   
    """

    first = 0
    last = len(List) - 1

    while first <= last:
        mid = (first + last)//2
        if item == List[mid]:
            return mid
        elif item < List[mid]:
                last = mid - 1
        else:
                first = mid + 1
    return -1

