import types

def flat_generator(list_of_lists):
    """Генератор по списку списков (один уровень вложенности)."""
    for inner in list_of_lists:
        for item in inner:
            yield item


def test_2():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
        flat_generator(list_of_lists_1),
        ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == \
           ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    # Тип — генератор
    gen = flat_generator([['a']])
    assert isinstance(gen, types.GeneratorType)
    assert next(gen) == 'a'
    try:
        next(gen)
        raise AssertionError("Ожидался StopIteration")
    except StopIteration:
        pass

    # Дополнительные проверки
    assert list(flat_generator([[], ['x'], [], ['y', 'z'], []])) == ['x', 'y', 'z']
    assert list(flat_generator([])) == []


if __name__ == '__main__':
    test_2()
    print('flat_generator: OK')
