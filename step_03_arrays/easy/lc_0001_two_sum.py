"""
Problem: LeetCode 1 - Two Sum
Link: https://leetcode.com/problems/two-sum/
Topic: Step 3.2 - Arrays (Easy)
Pattern: One-pass Hash Map (`value -> index`)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(N) hash map
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """Return indices of the two numbers in `nums` that add up to `target`."""
        seen: dict[int, int] = {}
        for i, num in enumerate(nums):
            need = target - num
            if need in seen:
                return [seen[need], i]
            seen[num] = i
        return []


if __name__ == "__main__":
    sol = Solution()

    assert sol.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert sol.twoSum([3, 2, 4], 6) == [1, 2]
    assert sol.twoSum([3, 3], 6) == [0, 1]
    print("LeetCode 1: all tests passed.")
