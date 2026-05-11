numbers = [2, 1, -7, -8, 1, 0, -2, 1, -2, 1, 2, -6, -7, -9, 0, 6, 1, 8, 4, 4, -1, 1]


def format_array(values, marked_indexes):
    result = []

    for index, value in enumerate(values):
        item = str(value)
        if index in marked_indexes:
            item += "*"
        result.append(item)

    return " ".join(result)


def compare_counts(before_count, between_count, after_count):
    if before_count == between_count == after_count:
        return f"{before_count} = {between_count} = {after_count}"

    relation_1 = "=" if before_count == between_count else ("<" if before_count < between_count else ">")
    relation_2 = "=" if between_count == after_count else ("<" if between_count < after_count else ">")
    return f"{before_count} {relation_1} {between_count} {relation_2} {after_count}"


def main():
    sorted_indexes = sorted(range(len(numbers)), key=lambda index: (numbers[index], index))
    first_min_index, second_min_index = sorted(sorted_indexes[:2])

    before_count = first_min_index
    between_count = second_min_index - first_min_index - 1
    after_count = len(numbers) - second_min_index - 1

    print(f"Масив {len(numbers)} елементів:")
    print(format_array(numbers, {first_min_index, second_min_index}))
    print(f"Кількість елементів до першого мінімального: {before_count}")
    print(f"Кількість елементів між двома мінімальними: {between_count}")
    print(f"Кількість елементів після другого мінімального: {after_count}")
    print(compare_counts(before_count, between_count, after_count))


if __name__ == "__main__":
    main()
