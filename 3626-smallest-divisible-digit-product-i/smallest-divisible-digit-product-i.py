class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        for i in range(n, n+t+1):
            if math.prod(int(d) for d in str(i))%t==0:
                return i 
        