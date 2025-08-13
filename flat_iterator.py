class FlatIterator:
    """Итератор по списку списков (один уровень вложенности)."""

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.outer_idx = 0
        self.inner_idx = 0

    def __iter__(self):
        return self

    def __next__(self):
        # Пропускаем пустые внутренние списки
        while self.outer_idx < len(self.list_of_list) and \
              self.inner_idx >= len(self.list_of_list[self.outer_idx]):
            self.outer_idx += 1
            self.inner_idx = 0

        if self.outer_idx >= len(self.list_of_list):
            raise StopIteration

        item = self.list_of_list[self.outer_idx][self.inner_idx]
        self.inner_idx += 1
        return item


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

    assert list(FlatIterator(list_of_lists_1)) == \
           ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    # Дополнительные проверки на пустые внутренние списки
    assert list(FlatIterator([[], ['x'], [], ['y', 'z'], []])) == ['x', 'y', 'z']
    assert list(FlatIterator([])) == []


if __name__ == '__main__':
    test_1()
    print('flat_iterator: OK')
