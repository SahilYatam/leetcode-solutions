# 73. Set Matrix Zeroes


class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> list[list[int]]:
        m = len(matrix)
        n = len(matrix[0])

        firstRowZero = False
        firstColZero = False

        # Check the first row
        for j in range(n):
            if matrix[0][j] == 0:
                firstRowZero = True
                break


        # Check the first col
        for i in range(m):
            if matrix[i][0] == 0:
                firstColZero = True
                break

        # Mark rows and columns using the first row and column
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        # Apply the markers to the inner matrix
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # Zero the first row if neccssary
        if firstRowZero:
            for j in range(n):
                matrix[0][j] = 0
                
        # Zero the first col if neccssary
        if firstColZero:
            for j in range(m):
                matrix[j][0] = 0

        return matrix

sol = Solution()

# matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
# Output: [[1,0,1],[0,0,0],[1,0,1]]

matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
# Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]

ans = sol.setZeroes(matrix)

for row in ans:
    print(row)
