class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        n = len(matrix)
        m = len(matrix[0])

        low = 0 
        high = m * n - 1

        while low <= high:
            mid = (low + high)//2

            rows = mid // m
            col = mid % m
            value = matrix [rows][col]

            if value == target:
                return True
            elif value < target:
                low = mid + 1
            else:
                high = mid - 1
        return False 
                