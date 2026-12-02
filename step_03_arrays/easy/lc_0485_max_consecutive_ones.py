"""
Problem: LeetCode 485 - Max Consecutive Ones
Link: https://leetcode.com/problems/max-consecutive-ones/
Topic: Step 3.1 - Arrays (Easy)
Pattern: Single-pass running streak counter (reset on 0, track running maximum)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(1) constant auxiliary space
"""


class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        """Return the maximum number of consecutive 1s in binary array `nums`."""
        max_count = 0
        current_count = 0

        for num in nums:
            if num == 1:
                current_count += 1
                if current_count > max_count:
                    max_count = current_count
            else:
                current_count = 0

        return max_count


if __name__ == "__main__":
    sol = Solution()

    assert sol.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]) == 3
    assert sol.findMaxConsecutiveOnes([1, 0, 1, 1, 0, 1]) == 2
    assert sol.findMaxConsecutiveOnes([0, 0, 0]) == 0
    print("LeetCode 485: all tests passed.")
