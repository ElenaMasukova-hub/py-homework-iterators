class FlatIterator:
    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.big_idx = 0
        self.small_idx = 0

    def __iter__(self):
        self.big_idx = 0
        self.small_idx = 0
        return self

    def __next__(self):
        while self.big_idx < len(self.list_of_list):
            if self.small_idx < len(self.list_of_list[self.big_idx]):
                item = self.list_of_list[self.big_idx][self.small_idx]
                self.small_idx += 1
                return item
            else:
                self.big_idx += 1
                self.small_idx = 0
        raise StopIteration

def test_1():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

if __name__ == '__main__':
    test_1()
    print("Задание 1 PASSED!")