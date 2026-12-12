class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = 1
        maxPrt = 0

        while right < len(prices):
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]
                maxPrt = max(profit, maxPrt)

            else:
                left = right
            
            right += 1

        return maxPrt
        