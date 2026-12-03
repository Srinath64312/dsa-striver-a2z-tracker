"""
Problem: LeetCode 75 - Sort Colors
Link: https://leetcode.com/problems/sort-colors/
Topic: Step 3.2 - Arrays (Medium)
Pattern: Dutch National Flag 3-Pointer Partition (`low`, `mid`, `high`)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(1) in-place modification
"""


class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """Sort array of 0s, 1s, and 2s in-place."""
        low, mid, high = 0, 0, len(nums) - 1
        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1


if __name__ == "__main__":
    sol = Solution()

    case1 = [2, 0, 2, 1, 1, 0]
    sol.sortColors(case1)
    assert case1 == [0, 0, 1, 1, 2, 2]

    case2 = [2, 0, 1]
    sol.sortColors(case2)
    assert case2 == [0, 1, 2]

    case3 = [0]
    sol.sortColors(case3)
    assert case3 == [0]
    print("LeetCode 75: all tests passed.")
