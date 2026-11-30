class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        minb=prices[0]
        maxp=0

        for i in prices:
            maxp=max(maxp,i-minb)
            minb=min(minb,i)

        return maxp
        