"""
Problem: LeetCode 26 - Remove Duplicates from Sorted Array
Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Topic: Step 3.1 - Arrays (Easy)
Pattern: Two Pointers (slow write pointer `k`, fast scan pointer `i`)
Verified Metrics: Accepted (1 ms runtime, beats 71.27%)

Complexity:
    Time:  O(N) single pass
    Space: O(1) in-place modification
"""


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        """Deduplicate sorted `nums` in-place and return the count of unique elements."""
        if not nums:
            return 0

        write_idx = 1
        for read_idx in range(1, len(nums)):
            if nums[read_idx] != nums[read_idx - 1]:
                nums[write_idx] = nums[read_idx]
                write_idx += 1

        return write_idx


if __name__ == "__main__":
    sol = Solution()

    case1 = [1, 1, 2]
    k1 = sol.removeDuplicates(case1)
    assert k1 == 2 and case1[:k1] == [1, 2]

    case2 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k2 = sol.removeDuplicates(case2)
    assert k2 == 5 and case2[:k2] == [0, 1, 2, 3, 4]

    assert sol.removeDuplicates([]) == 0
    print("LeetCode 26: all tests passed.")
