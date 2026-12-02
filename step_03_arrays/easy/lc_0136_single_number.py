"""
Problem: LeetCode 136 - Single Number
Link: https://leetcode.com/problems/single-number/
Topic: Step 3.1 - Arrays (Easy)
Pattern: Bitwise XOR accumulator (`a ^ a = 0` and `a ^ 0 = a`)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(1) constant auxiliary space
"""


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        """Return the element that appears once while every other element appears twice."""
        ans = 0
        for num in nums:
            ans ^= num
        return ans


if __name__ == "__main__":
    sol = Solution()

    assert sol.singleNumber([2, 2, 1]) == 1
    assert sol.singleNumber([4, 1, 2, 1, 2]) == 4
    assert sol.singleNumber([1]) == 1
    print("LeetCode 136: all tests passed.")
