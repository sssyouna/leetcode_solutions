class Solution:
    def minimumPushes(self, word: str) -> int:
        x=len(word)
        if x<=8 :return x

        num=0
        cases= (x // 8) #fastest way to round up since the ciel wont be included in the for , and will be used with rest
        rest=x%8 
        for i in range(1,cases+1):
            num+=8*i
        num+=rest*(cases+1)
        return num 
        