"""
Problem: LeetCode 48 - Rotate Image
Link: https://leetcode.com/problems/rotate-image/
Topic: Step 3.2 - Arrays / Matrix (Medium)
Pattern: Transpose across main diagonal (`j > i`) + reverse each row
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(N^2)
    Space: O(1) in-place modification
"""


class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """Rotate square `matrix` 90 degrees clockwise in-place."""
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for row in matrix:
            row.reverse()


if __name__ == "__main__":
    sol = Solution()

    m1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    sol.rotate(m1)
    assert m1 == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

    m2 = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    sol.rotate(m2)
    assert m2 == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]
    print("LeetCode 48: all tests passed.")
