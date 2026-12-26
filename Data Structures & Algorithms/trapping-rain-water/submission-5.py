class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        for i in range(len(height)- 1):
            cur = height[i]
            if i == 0:
                continue 
            leftmax = max(height[:i+1])
            rightmax = max(height[-1:i-1:-1])

            n = min(leftmax,rightmax) - cur
            if n>0:

                res+= n

        return res

        