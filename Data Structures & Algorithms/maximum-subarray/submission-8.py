class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        if len(nums)==1:
            return nums[0]

        res=nums[0]
        curr=0

        for i in nums:
            curr=max(curr+i,i)
            res=max(curr,res)

        return res
        