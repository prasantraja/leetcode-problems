class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = 0
        col = len(matrix[0])-1

        while rows < len(matrix) and col >= 0:
            value = matrix[rows][col]

            if value == target:
                return True
            elif value > target:
                col -= 1
            else:
                rows += 1
        return False

        