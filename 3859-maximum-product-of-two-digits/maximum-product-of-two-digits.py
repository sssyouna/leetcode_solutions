class Solution:
    def maxProduct(self, n: int) -> int:
        table=[int(x) for x in str(n)]
        max=0
        for i,k in enumerate(table):
            for j in range(i+1,len(table)):
                if max< table[i]*table[j]:
                    max=table[i]*table[j]
        return max

        