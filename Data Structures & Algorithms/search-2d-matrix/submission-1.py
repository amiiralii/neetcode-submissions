class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        start, end = 0, len(matrix)-1
        row = -1
        while start <= end:
            half = (start + end) // 2
            if matrix[half][0] == target:
                return True
            elif matrix[half][0] < target:
                row = half
                start = half + 1
            elif matrix[half][0] > target:
                row = half - 1
                end = half - 1
        
        start, end = 0, len(matrix[row])-1
        while start <= end:
            half = (start + end) // 2
            if matrix[row][half] == target:
                return True
            elif matrix[row][half] < target:
                start = half + 1
            elif matrix[row][half] > target:
                end = half - 1
        return False
            