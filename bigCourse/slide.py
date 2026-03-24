def binary_search(list_sorted, element_to_find):
    low = 0
    print(low, " low")
    high = len(list_sorted) - 1  # Korrektur: höchste Position in der Liste

    while low <= high:

        mid = (low + high) // 2  # Ganzzahldivision, um einen validen Index zu erhalten

        print(mid, "mid")

        if list_sorted[mid] == element_to_find:  # Falls das Element gefunden wurde
            return mid
        elif element_to_find < list_sorted[mid]:  # Falls das Element links liegt
            high = mid - 1
            print("the second case")
        else:  # Falls das Element rechts liegt
            print("the third case")
            low = mid + 1

    return -1


list1 = [3, 5, 67, 32, 45, 56, 23, 13]
print(binary_search(list1, 3))
print(list1)