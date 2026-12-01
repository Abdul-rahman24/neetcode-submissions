class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        n=len(temperatures)
        stack=[]
        l=[0]*n

        for i in range(n):

            while stack and temperatures[i]>temperatures[stack[-1]]:
                prev=stack.pop()
                l[prev]=i-prev

            stack.append(i)
        return l

        