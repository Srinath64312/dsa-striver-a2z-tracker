"""
Problem: LeetCode 189 - Rotate Array
Link: https://leetcode.com/problems/rotate-array/
Topic: Step 3.1 - Arrays (Medium)
Pattern: 3-Step In-Place Array Reversal (whole -> first k -> remaining n - k)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N)
    Space: O(1) in-place modification
"""


class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """Rotate `nums` to the right by `k` steps in-place."""
        n = len(nums)
        if n == 0:
            return
        k %= n

        def reverse(l: int, r: int) -> None:
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1

        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)


if __name__ == "__main__":
    sol = Solution()

    case1 = [1, 2, 3, 4, 5, 6, 7]
    sol.rotate(case1, 3)
    assert case1 == [5, 6, 7, 1, 2, 3, 4]

    case2 = [-1, -100, 3, 99]
    sol.rotate(case2, 2)
    assert case2 == [3, 99, -1, -100]

    case3 = [1, 2]
    sol.rotate(case3, 5)
    assert case3 == [2, 1]
    print("LeetCode 189: all tests passed.")
