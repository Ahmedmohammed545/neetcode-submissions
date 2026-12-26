class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        sell = 0
        bought = True 
        for i in range(len (prices) - 1):
            if prices[i+1] > prices[i]:
                buy = i 
                bought = True
            if prices[i + 1] < prices[i] and bought:
                sell = i
                bought = False 
        

        return prices[sell] - prices[buy]

