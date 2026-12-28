def get_last_items(items, n):
    result = []

    start = len(items) - n

    for i in range(start, len(items) - 1):
        result.append(items[i])

    return result


numbers = [1, 2, 3, 4, 5]

print(get_last_items(numbers, 3))
