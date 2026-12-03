"""
Problem: LeetCode 169 - Majority Element
Link: https://leetcode.com/problems/majority-element/
Topic: Step 3.2 - Arrays (Easy)
Pattern: Boyer-Moore Voting Algorithm
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(1) constant auxiliary space
"""


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        """Return the element appearing more than floor(n / 2) times in `nums`."""
        candidate = 0
        count = 0
        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if num == candidate else -1
        return candidate


if __name__ == "__main__":
    sol = Solution()

    assert sol.majorityElement([3, 2, 3]) == 3
    assert sol.majorityElement([2, 2, 1, 1, 1, 2, 2]) == 2
    assert sol.majorityElement([1]) == 1
    print("LeetCode 169: all tests passed.")
