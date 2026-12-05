"""
Problem: LeetCode 31 - Next Permutation
Link: https://leetcode.com/problems/next-permutation/
Topic: Step 3.2 - Arrays (Medium)
Pattern: Right-to-left pivot search, swap with next greater element, reverse suffix
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N)
    Space: O(1) in-place modification
"""


class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """Rearrange `nums` into its lexicographically next greater permutation in-place."""
        n = len(nums)
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        if i >= 0:
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]

        l, r = i + 1, n - 1
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1


if __name__ == "__main__":
    sol = Solution()

    case1 = [1, 2, 3]
    sol.nextPermutation(case1)
    assert case1 == [1, 3, 2]

    case2 = [3, 2, 1]
    sol.nextPermutation(case2)
    assert case2 == [1, 2, 3]

    case3 = [1, 3, 2]
    sol.nextPermutation(case3)
    assert case3 == [2, 1, 3]
    print("LeetCode 31: all tests passed.")
