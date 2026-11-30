class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left=1
        right=max(piles)
        res=right

        while left<=right:

            m=(left+right)//2
            time=0

            for i in piles:
                

                time+=math.ceil(float(i)/m)

            if time<=h:
                res=m
                right=m-1

            else:
                left=m+1

        return res

        