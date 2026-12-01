class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0

        k=set()

        res=0

        for right in range(len(s)):

            while s[right] in k:
                k.remove(s[left])
                left+=1

            k.add(s[right])

            res=max(res,right-left+1)

        return res
