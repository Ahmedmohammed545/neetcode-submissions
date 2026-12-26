class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        for i in range(len(height)-1):
            left = max(height[0,i+1])
            right = max(height[-1,i-1,-1])
            w = min(left,right) - height[i]
            res+= w
    
        return res

        