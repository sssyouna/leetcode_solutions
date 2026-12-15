class Solution:
    def checkDivisibility(self, n: int) -> bool:
        digits=[int(x) for x in str(n)]
        sum_=sum(digits)
        prod=math.prod(digits)
        return True if n % (sum_ + prod)==0 else False
        