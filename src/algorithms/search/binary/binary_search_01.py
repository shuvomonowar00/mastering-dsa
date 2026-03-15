from typing import List


def binarySearchFunc(items: List, target: int):
    left = 0
    right = len(items) - 1

    while left <= right:
        mid = (left + (right - left)) // 2

        if target == items[mid]:
            return mid
        else:
            if target < items[mid]:
                right = mid - 1
            elif target > items[mid]:
                left = mid + 1
    
    return -1


result = binarySearchFunc([1,2,3,4,5,6,7,8,9], 6)
print(result)


                

