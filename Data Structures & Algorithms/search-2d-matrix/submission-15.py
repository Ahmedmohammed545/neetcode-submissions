class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        top, bot = 0, rows - 1

        # 1. Binary search to find the target row
        while top <= bot:
            mid = (top + bot) // 2
            if matrix[mid][-1] < target:
                top = mid + 1
            elif matrix[mid][0] > target:
                bot = mid - 1       # Fix 1: bot, not bottom
            else:
                break

        if not (top <= bot):
            return False

        # 2. Binary search within that row
        start, end = 0, cols - 1
        while start <= end:
            m = (start + end) // 2
            if matrix[mid][m] > target:
                end = m - 1         # Fix 2: m, not mid
            elif target > matrix[mid][m]:
                start = m + 1       # (Note: you already had start = m + 1 here? Double-check!)
            else:
                return True

        return False