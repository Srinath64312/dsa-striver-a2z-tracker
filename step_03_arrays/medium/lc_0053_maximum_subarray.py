"""
Problem: LeetCode 53 - Maximum Subarray
Link: https://leetcode.com/problems/maximum-subarray/
Topic: Step 3.2 - Arrays (Medium)
Pattern: Kadane's Algorithm (running `curr_sum` vs restarting at `num`)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(1) constant auxiliary space
"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        """Return the largest possible sum of any non-empty contiguous subarray."""
        curr_sum = best_sum = nums[0]
        for num in nums[1:]:
            curr_sum = max(num, curr_sum + num)
            if curr_sum > best_sum:
                best_sum = curr_sum
        return best_sum


if __name__ == "__main__":
    sol = Solution()

    assert sol.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert sol.maxSubArray([1]) == 1
    assert sol.maxSubArray([5, 4, -1, 7, 8]) == 23
    assert sol.maxSubArray([-3, -1, -2]) == -1
    print("LeetCode 53: all tests passed.")
