class Solution:
    def maxArea(self, heights: List[int]) -> int:

        dict = {}
        for i in range(len(heights)):
            num = heights[i]
            for j in range(i+1, len(heights)):
                dict[(i,j)] = min(heights[i],heights[j]) * (j-i)

        big = -1
        print(dict)
        return max(list(dict.values))
        

        