class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r = 0,1
        profit = 0
        while r < len(prices):
            p = prices[r] - prices[l]
            if p > profit:
                profit = p
                
            if prices[r] < prices[l]: 
                l = r

            r += 1
        
        return profit 
            

                
