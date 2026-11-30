class Solution:
    def sumAndMultiply(self, n: int) -> int:
        if n==0:
            return 0
        digit=""
        som=0
        for char in str(n):
            if int(char)!=0:
                digit+=char
        for char in digit:
            som+=int(char)
           
        return som* int(digit)


        