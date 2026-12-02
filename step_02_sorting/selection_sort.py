"""
Problem: Selection Sort (Striver A2Z #1031)
Topic: Step 2 - Sorting Basics
Pattern: Repeatedly select the minimum element from the unsorted suffix and swap it into place.

Complexity:
    Time:  O(N^2) in best, average, and worst cases
    Space: O(1) auxiliary space (in-place)
"""


def selection_sort(arr: list[int]) -> list[int]:
    """Sort `arr` in ascending order in-place using Selection Sort."""
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


if __name__ == "__main__":
    assert selection_sort([13, 46, 24, 52, 20, 9]) == [9, 13, 20, 24, 46, 52]
    assert selection_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert selection_sort([]) == []
    print("Selection Sort: all tests passed.")
