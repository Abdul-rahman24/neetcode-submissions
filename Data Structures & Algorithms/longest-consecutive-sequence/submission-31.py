class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res=0
        k=set(nums)

        for i in k:

            if i-1 not in k:
                curr=i
                long=1

                while curr+1 in k:
                    curr+=1
                    long+=1

                res=max(long,res)

        return res


        