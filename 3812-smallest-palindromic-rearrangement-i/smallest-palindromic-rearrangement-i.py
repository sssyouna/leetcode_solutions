class Solution:
    def smallestPalindrome(self, s: str) -> str:
        n=len(s)

        frequency=Counter([x for x in s[:n>>1]])

        half="".join(x * frequency[x] for x in ascii_lowercase)
        mid=s[n>>1] if n&1==1 else ""

        return half+mid+half[::-1]
       

        