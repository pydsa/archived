def binary_search(List, item):
    first = 0
    last = len(List) - 1

    while first <= last:
        mid = (first + last)//2
        if item == List[mid]:
            return mid
        elif item < List[mid]:
                last = mid
        else:
                first = mid + 1
    return None

