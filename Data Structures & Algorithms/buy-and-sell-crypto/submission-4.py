class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r = 0, r
        profit = 0
        while r<len(prices):
            if prices[r] > prices[l]:
                p = prices[r] - prices[l]
                if p > profit:
                    profit = p
                l += 1
            
            else:
                l = r 
            
            r+=1 
        
        return profit

            