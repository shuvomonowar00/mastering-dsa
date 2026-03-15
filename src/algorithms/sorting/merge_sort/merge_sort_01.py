from typing import List


def merge_sort(arr: List[int]):
    # Dividing part
    l = len(arr)
    # Base case
    if l <= 1:
        return arr
    hl = l // 2
    left = arr[:hl]
    right = arr[hl:]
    left = merge_sort(left)
    right = merge_sort(right)

    return merge(left, right)

def merge(left, right):
    i = j = 0
    arr = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr.append(left[i])
            i += 1
        else:
            arr.append(right[j])
            j += 1
    arr.extend(left[i:])
    arr.extend(right[j:])
    return arr

if __name__ == "__main__":
    print(merge_sort([2, 8, 1, 4, 5, 9]))


    
