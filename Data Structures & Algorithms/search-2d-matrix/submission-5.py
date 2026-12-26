class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        brute = []
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                brute.append(matrix[i][j
                ])
 
        start = 0
        end = len(brute) -1
        while start <= end:
            
            mid = (start + end) // 2 
            print(mid)
            if brute[mid] == target:
                return True 

            if brute[mid] > target:
                end = mid - 1
            else:
                start = mid+1

        return False

        