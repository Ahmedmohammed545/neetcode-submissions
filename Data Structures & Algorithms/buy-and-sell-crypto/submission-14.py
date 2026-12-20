class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r = 0, 1
        pr = 0 
        while r<len(prices): 

            if prices[r]<prices[l]:
                l = r 
                r += 1
                continue 
            pr = max(pr, prices[r] - prices[l]) 

            r+=1 

        return pr 
            

                
