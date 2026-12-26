class Solution:
    def maxArea(self, heights: List[int]) -> int:

        dict = {}
        for i in range(len(heights)):
            num = heights[i]
            for j in range(i+1, len(heights)):
                if i ==1 and j == 7:
                    print(i,j)
                    print(min(heights[i],heights[j]))
                    print(j-i)
                dict[(i,j)] = min(heights[i],heights[j]) * (j-i)


        print(dict)
        