class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        if len(s)<=2:
            return s.count('1')
        start=0
        segments=[]
        condidate=0
        delta=0
        for i in range(1,len(s)):
            if s[i]!=s[i-1]:
                segments.append(s[start:i])
                start=i
            if i==len(s)-1:
                segments.append(s[start:])
        for i in range(1, len(segments)-1):
            seg = segments[i]
            if seg[0] =='1':
                delta=len(segments[i-1])+len(segments[i+1])
                if delta>condidate:
                    condidate=delta
        return s.count('1') + condidate

            


