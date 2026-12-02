"""
Problem: LeetCode 1752 - Check if Array Is Sorted and Rotated
Link: https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/
Topic: Step 3.1 - Arrays (Easy)
Pattern: Circular drop count (`nums[i] > nums[(i + 1) % n]` can occur at most once)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(1) constant auxiliary space
"""


class Solution:
    def check(self, nums: list[int]) -> bool:
        """Return True if `nums` is a non-decreasing array rotated zero or more times."""
        n = len(nums)
        drops = 0
        for i in range(n):
            if nums[i] > nums[(i + 1) % n]:
                drops += 1
                if drops > 1:
                    return False
        return True


if __name__ == "__main__":
    sol = Solution()

    assert sol.check([3, 4, 5, 1, 2]) is True
    assert sol.check([2, 1, 3, 4]) is False
    assert sol.check([1, 2, 3]) is True
    assert sol.check([1, 1, 1]) is True
    print("LeetCode 1752: all tests passed.")
