class Solution:
    def maxArea(self, heights: List[int]) -> int:

        big = 0 

        l,r = 0 ,len(heights)-1

        while l<r:
            first = min(heights[l], heights[r]) 
            second =  r - l
            water = first * second
            if water > big:
                big = water 
            
            if heights[l] == first:
                l+= 1
            else:
                r-= 1 

        return big
            

        

        