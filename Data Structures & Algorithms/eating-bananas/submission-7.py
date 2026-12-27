class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        import math

        l,r = 1,max(piles) 

        while l <= r: 
            k = (l + r) // 2 
            time = 0 
            
            for el in piles: 
                time+=math.ceil(el/k) 
            
            if time > h: 
                l = k + 1
            
            elif time <= h: 
                r = k - 1 
                res = k 


        return res
        

        