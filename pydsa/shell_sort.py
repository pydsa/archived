# Shell Sort
# Complexity: Best case: O(n log2 n), Average case: depends on gap sequence, Worst case: О(n^2)

def shell_sort(a):

   """
    Sorts the list 'a' using shell sort algorithm
    >>> from pydsa import shell_sort
    >>> a = [3, 4, 2, 1, 12, 9]
    >>> shell_sort(a)
    [1, 2, 3, 4, 9, 12]
    """

    inc = len(a) / 2
    while inc:
        for i in range(len(a)):
            j = i
            temp = a[i]
            while j >= inc and a[j-inc] > temp:
                a[j] = a[j - inc]
                j -= inc
            a[j] = temp
        inc = inc/2 if inc/2 else (0 if inc==1 else 1)
    return a
