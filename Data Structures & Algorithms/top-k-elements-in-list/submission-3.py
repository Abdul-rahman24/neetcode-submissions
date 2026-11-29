class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict={}

        for i in nums:
            dict[i]=dict.get(i,0)+1

        t=[]

        for num,cnt in dict.items():
            t.append([cnt,num])

        t.sort()

        s=[]

        while len(s)<k:
            s.append(t.pop()[1])

        return s


        
        
        