class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        dict={}
        
        for i in strs:
            k=tuple(sorted(i))

            if k not in dict:
                dict[k]=[]

            dict[k].append(i)

        return list(dict.values())

            