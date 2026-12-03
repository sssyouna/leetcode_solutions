class Solution:
    def minimumPushes(self, word: str) -> int:
        x=len(word)
        if x<=8 :return x
        num=0
        c= (x // 8) 
        rest =x%8
        y=int ((c*(c+1))/2)
        return y*8+rest*(c+1)