"""
Problem: LeetCode 283 - Move Zeroes
Link: https://leetcode.com/problems/move-zeroes/
Topic: Step 3.1 - Arrays (Easy)
Pattern: Two Pointers (write pointer `left`, scan pointer `right` with in-place swap)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(1) in-place modification
"""


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """Move all zeroes in `nums` to the end in-place while preserving non-zero order."""
        left = 0
        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1


if __name__ == "__main__":
    sol = Solution()

    case1 = [0, 1, 0, 3, 12]
    sol.moveZeroes(case1)
    assert case1 == [1, 3, 12, 0, 0]

    case2 = [0]
    sol.moveZeroes(case2)
    assert case2 == [0]

    case3 = [1, 2, 3]
    sol.moveZeroes(case3)
    assert case3 == [1, 2, 3]
    print("LeetCode 283: all tests passed.")
