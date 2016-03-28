from pydsa.binary_search import binary_search
def test_binary_search():
        List = [1, 3, 5, 7, 9, 10]
        item = 5
        assert(binary_search(List, item) == 2)
