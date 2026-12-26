class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        pr = 0
        for i in range(len(prices)):
            buy = prices[i]
            for j in range (i,len(prices)):
                sell = prices[j]
                if buy - sell > pr: 
                    pr = buy - sell 
        
        return pr
                
