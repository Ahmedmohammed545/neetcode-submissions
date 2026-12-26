class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0]) 

        top, bot = 0, len(matrix) -1

        while top <= bot:
            mid = (top + bot) // 2 
        
            if matrix[mid][-1] < target:
                top = mid + 1
            elif matrix[mid][0] > target:
                bottom = mid - 1 
            else:
                break 
        
        if not (top <= bot):
            return False 

        start, end = 0, len(matrix[mid])- 1
        
        while start <= end:
            m = (start + end )//2 
            
            if matrix[mid][m] > target: 
                end = mid - 1
            elif target > matrix[mid][m]:
                start = mid + 1 
            else:
                return True
        
        return False

        