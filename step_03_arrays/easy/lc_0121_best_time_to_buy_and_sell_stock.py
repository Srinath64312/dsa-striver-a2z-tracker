"""
Problem: LeetCode 121 - Best Time to Buy and Sell Stock
Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Topic: Step 3.2 - Arrays (Easy)
Pattern: Single-Pass Greedy (track running `min_price` and `max_profit`)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N) single pass
    Space: O(1) constant auxiliary space
"""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        """Return the maximum profit achievable from one buy and one later sell."""
        min_price = float("inf")
        max_profit = 0
        for price in prices:
            if price < min_price:
                min_price = price
            elif price - min_price > max_profit:
                max_profit = price - min_price
        return max_profit


if __name__ == "__main__":
    sol = Solution()

    assert sol.maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert sol.maxProfit([7, 6, 4, 3, 1]) == 0
    assert sol.maxProfit([2, 4, 1]) == 2
    print("LeetCode 121: all tests passed.")
