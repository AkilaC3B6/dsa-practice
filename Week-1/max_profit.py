class Solution(object):
    def maxProfit(self, prices):
        min_prices = prices[0]
        max_profit = 0
        for i in range (1,len(prices)):
            if prices[i] < min_prices:
                min_prices = prices[i]
            profit = prices[i] - min_prices
            if profit > max_profit:
                max_profit = profit
        return max_profit

prices = [7,1,5,3,6,4]
obj = Solution()
obj.maxProfit(prices)
print(obj.maxProfit(prices))