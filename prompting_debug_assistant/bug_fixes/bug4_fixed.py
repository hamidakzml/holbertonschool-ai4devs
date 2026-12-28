def get_last_items(items, n):
    result = []

    start = len(items) - n

    for i in range(start, len(items)):
        result.append(items[i])

    return result


numbers = [1, 2, 3, 4, 5]

print(get_last_items(numbers, 3))

assert get_last_items([1, 2, 3, 4, 5], 3) == [3, 4, 5]
assert get_last_items([1, 2, 3], 3) == [1, 2, 3]
assert get_last_items([1, 2, 3], 1) == [3]
