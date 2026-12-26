class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        brute = []
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                brute.append(matrix[i][j
                ])
        
        print(brute)

        start = 0
        end = len(brute)
        while start <= end:
            
            mid = (start + end)//2 
            if brute[mid] == target:
                return True 

            if brute[mid] > target:
                start = mid +1 
            else:
                end = mid 
        
        return False

        