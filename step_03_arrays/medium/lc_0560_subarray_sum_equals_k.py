"""
Problem: LeetCode 560 - Subarray Sum Equals K
Link: https://leetcode.com/problems/subarray-sum-equals-k/
Topic: Step 3.2 - Arrays (Medium)
Pattern: Prefix Sum + Frequency Hash Map (`prefix_counts = {0: 1}`)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(N) hash map
"""


class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        """Return the total number of contiguous subarrays whose sum equals `k`."""
        prefix_counts: dict[int, int] = {0: 1}
        curr_sum = 0
        ans = 0

        for num in nums:
            curr_sum += num
            ans += prefix_counts.get(curr_sum - k, 0)
            prefix_counts[curr_sum] = prefix_counts.get(curr_sum, 0) + 1

        return ans


if __name__ == "__main__":
    sol = Solution()

    assert sol.subarraySum([1, 1, 1], 2) == 2
    assert sol.subarraySum([1, 2, 3], 3) == 2
    assert sol.subarraySum([1, -1, 0], 0) == 3
    print("LeetCode 560: all tests passed.")
