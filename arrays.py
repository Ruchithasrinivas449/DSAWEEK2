def largest_and_smallest(nums):
    if not nums:
        raise ValueError("List must not be empty")
    return max(nums), min(nums)


def second_largest(nums):
    """Return the second distinct largest value, or None if it doesn't exist."""
    largest = second = None

    for number in nums:
        if largest is None or number > largest:
            second, largest = largest, number
        elif number != largest and (second is None or number > second):
            second = number

    return second


def reverse_array(nums):
    return nums[::-1]


def remove_duplicates(nums):
    """Remove duplicates while preserving their original order."""
    return list(dict.fromkeys(nums))


def find_duplicates(nums):
    """Return each duplicated value once."""
    seen = set()
    duplicates = []

    for number in nums:
        if number in seen and number not in duplicates:
            duplicates.append(number)
        seen.add(number)

    return duplicates


def linear_search(nums, target):
    """Return the target's index, or -1 if it isn't found."""
    for index, value in enumerate(nums):
        if value == target:
            return index
    return -1


def bubble_sort(nums):
    """Return a sorted copy of the list."""
    result = nums.copy()

    for end in range(len(result) - 1, 0, -1):
        swapped = False

        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = (
                    result[index + 1],
                    result[index],
                )
                swapped = True

        if not swapped:
            break

    return result


if __name__ == "__main__":
    numbers = [4, 1, 9, 2, 9]

    print("Largest and smallest:", largest_and_smallest(numbers))
    print("Second largest:", second_largest(numbers))
    print("Reversed:", reverse_array(numbers))
    print("Without duplicates:", remove_duplicates(numbers))
    print("Duplicates:", find_duplicates(numbers))
    print("Index of 9:", linear_search(numbers, 9))
    print("Sorted:", bubble_sort(numbers))