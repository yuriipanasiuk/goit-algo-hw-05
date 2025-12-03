def binary_search(lists, target):
    low = 0
    heigh = len(lists) - 1
    iterations = 0
    upper_bound = None

    while low <= heigh:
        iterations += 1

        mid = (low + heigh) // 2
        guess = lists[mid]

        if guess > target:
            upper_bound = guess
            heigh = mid - 1

        elif guess < target:
            low = mid + 1

        else:
            return (iterations, guess)

    return (iterations, upper_bound)


if __name__ == "__main__":
    nums = [i * 0.5 for i in range(2, 41)]
    target = 5.22

    res = binary_search(nums, target)

    if res[1] is not None:
        print(f"кількість ітерацій: {res[0]}, верхня межа: {res[1]}")
    else:
        print(f"елемент не знайдено")
