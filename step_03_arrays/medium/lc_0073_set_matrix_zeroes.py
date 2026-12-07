"""
Problem: LeetCode 73 - Set Matrix Zeroes
Link: https://leetcode.com/problems/set-matrix-zeroes/
Topic: Step 3.2 - Arrays / Matrix (Medium)
Pattern: In-place Row 0 and Col 0 marker flags (`row0_zero`, `col0_zero`)
Verified Status: Accepted (python3) on Srinath64312

Complexity:
    Time:  O(M * N)
    Space: O(1) extra space
"""


class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """Modify `matrix` in-place so rows and columns containing 0 become all 0s."""
        m, n = len(matrix), len(matrix[0])
        row0_zero = any(matrix[0][j] == 0 for j in range(n))
        col0_zero = any(matrix[i][0] == 0 for i in range(m))

        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        if row0_zero:
            for j in range(n):
                matrix[0][j] = 0
        if col0_zero:
            for i in range(m):
                matrix[i][0] = 0


if __name__ == "__main__":
    sol = Solution()

    m1 = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    sol.setZeroes(m1)
    assert m1 == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]

    m2 = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    sol.setZeroes(m2)
    assert m2 == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
    print("LeetCode 73: all tests passed.")
