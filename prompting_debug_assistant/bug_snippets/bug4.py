def get_last_items(items, n):
    return items[len(items)-n-1:]

numbers = [1, 2, 3, 4, 5]
print(get_last_items(numbers, 2))
