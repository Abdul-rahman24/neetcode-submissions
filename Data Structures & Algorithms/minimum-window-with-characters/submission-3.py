class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t:
            return ""
        

        need={}
        for i in t:
            need[i]=need.get(i,0)+1

        window={}
        min_c=float("inf")
        left=0
        have=0
        h=len(need)
        result=""

        for right in range(len(s)):

            k=s[right]

            window[k]=window.get(k,0)+1

            if k in need and window[k]==need[k]:
                have+=1

            while have==h:
                if right-left+1<min_c:
                    min_c=right-left+1
                    result=s[left:right+1]

                window[s[left]]-=1
                if s[left] in need and window[s[left]]<need[s[left]]:
                    have-=1

                left+=1

        return result

