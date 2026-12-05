"""
Problem: LeetCode 128 - Longest Consecutive Sequence
Link: https://leetcode.com/problems/longest-consecutive-sequence/
Topic: Step 3.2 - Arrays (Medium)
Pattern: Hash Set Sequence Starts (`num - 1 not in num_set`)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) average
    Space: O(N) hash set
"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        """Return the length of the longest consecutive elements sequence."""
        num_set = set(nums)
        longest = 0

        for num in num_set:
            if num - 1 not in num_set:
                streak = 1
                while num + streak in num_set:
                    streak += 1
                if streak > longest:
                    longest = streak

        return longest


if __name__ == "__main__":
    sol = Solution()

    assert sol.longestConsecutive([100, 4, 200, 1, 3, 2]) == 4
    assert sol.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert sol.longestConsecutive([]) == 0
    print("LeetCode 128: all tests passed.")
