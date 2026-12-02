"""
Problem: LeetCode 268 - Missing Number
Link: https://leetcode.com/problems/missing-number/
Topic: Step 3.1 - Arrays (Easy)
Pattern: Bitwise XOR (cancels paired indices `0..n-1` and array values; `n` seeded initially)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(1) constant auxiliary space
"""


class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        """Return the single number in `[0, n]` missing from `nums`."""
        ans = len(nums)
        for i, num in enumerate(nums):
            ans ^= i ^ num
        return ans


if __name__ == "__main__":
    sol = Solution()

    assert sol.missingNumber([3, 0, 1]) == 2
    assert sol.missingNumber([0, 1]) == 2
    assert sol.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    print("LeetCode 268: all tests passed.")
