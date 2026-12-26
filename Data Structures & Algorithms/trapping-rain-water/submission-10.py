class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        res = 0
        l = 0
        r = len(height) - 1 
           
        leftmax = height[l]
        rightmax = height[r]
             
        while l < r:

            if leftmax < rightmax:

                l += 1
                n = max(leftmax, height[l]) 
                res+= n- height[l]
            
            else:
                r -= 1
                n = max(rightmax,height[r])
                res += n - height[r]
        
        
        return res


            

        