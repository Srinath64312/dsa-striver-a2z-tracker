"""
Problem: LeetCode 2149 - Rearrange Array Elements by Sign
Link: https://leetcode.com/problems/rearrange-array-elements-by-sign/
Topic: Step 3.2 - Arrays (Medium)
Pattern: Dual placement pointers (`pos = 0`, `neg = 1`, step `+2`)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(N) output array
"""


class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        """Return alternating positive/negative array preserving relative order."""
        ans = [0] * len(nums)
        pos, neg = 0, 1
        for num in nums:
            if num > 0:
                ans[pos] = num
                pos += 2
            else:
                ans[neg] = num
                neg += 2
        return ans


if __name__ == "__main__":
    sol = Solution()

    assert sol.rearrangeArray([3, 1, -2, -5, 2, -4]) == [3, -2, 1, -5, 2, -4]
    assert sol.rearrangeArray([-1, 1]) == [1, -1]
    print("LeetCode 2149: all tests passed.")
