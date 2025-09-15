


def quicksort(arr):
    if len(arr) <= 1:
        return arr  # Base case
    
    pivot = arr[len(arr) // 2]   # Choose middle element as pivot
    print("Pivot is ", pivot)

    left = [x for x in arr if x < pivot]
    print(left)

    middle = [x for x in arr if x == pivot]
    print(middle)

    right = [x for x in arr if x > pivot]
    print(right)
    
    print("-------------------------------------")
    

    return quicksort(left) + middle + quicksort(right)


# Example
nums = [7, 6, 8, 2, 3, 5, 9, 0, 1, 4]
print(quicksort(nums))

"""
numbs2 = [255, 918, 788, 304, 164, 968, 478, 536, 438, 211,
 655, 338, 176, 28, 635, 843, 161, 81, 84, 971,
 799, 699, 487, 221, 523, 680, 994, 488, 445, 555,
 278, 859, 282, 279, 805, 576, 38, 548, 271, 51,
 85, 50, 35, 69, 437, 650, 96, 362, 581, 687,
 460, 330, 91, 501, 389, 863, 822, 670, 809, 333,
 801, 777, 475, 367, 763, 808, 600, 974, 967, 791,
 667, 78, 139, 301, 760, 429, 704, 391, 622, 800,
 26, 766, 237, 773, 716, 688, 956, 458, 205, 950,
 694, 542, 210, 455, 167, 638, 708, 328, 232, 820]

print(quicksort(numbs2))"""
