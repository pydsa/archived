from pydsa.binary_search import binary_search
from random import randint


def test_binary_search():
    List = [randint(1, 10) for i in range(10)]
    item = randint(1, 10)
    List = sorted(List)
    ans = binary_search(List, item)
    ans1 = binary_search(List, item, True)
    ans2 = binary_search(List, item, True, 0, len(List) - 1)
    if(ans == -1 or ans1 == ans2 == -1):
        assert item not in List
    elif(ans != -1):
        assert List[ans] == item
    else:
        assert List[ans1] == item == List[ans2]
