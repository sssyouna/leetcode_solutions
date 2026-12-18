class Solution:
    def smallestPalindrome(self, s: str) -> str:
        half=len(s)//2
        if len(s)&1==1:
            first_half= "".join(sorted(s[:half]))
            second_half= "".join(sorted(s[half+1:], reverse=True))
            return first_half+s[half]+second_half 
        else :
            first_half= "".join(sorted(s[:half]))
            second_half= "".join(sorted(s[half:], reverse=True))
            return first_half+second_half

        