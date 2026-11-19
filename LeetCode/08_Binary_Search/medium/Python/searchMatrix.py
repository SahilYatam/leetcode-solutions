# 74. Search a 2D Matrix

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        # m is row length and n is col length
        m = len(matrix)
        n = len(matrix[0])

        # left and right pointers
        left = 0
        right = m * n - 1

        while left <= right:
            # Calculate mid
            mid = left + (right - left) // 2

            # Convert mid into row and col
            row = mid // n
            col = mid % n

            if matrix[row][col] < target:
                left = mid + 1
            elif matrix[row][col] > target:
                right = mid - 1
            else:
                return True

        return False




sol = Solution()

matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
target = 3
# Output: True

print(sol.searchMatrix(matrix, target))

        