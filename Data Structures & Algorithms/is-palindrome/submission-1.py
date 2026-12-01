class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower().replace(" ","")
        for i in range(len(s)):
            if not (s[i].isnumeric() or s[i].isalpha()):
                s = s.strip(s[i]) 
        start, end = -1, len(s)
        while start < end:
            start += 1
            end -= 1
            if s[start] != s[end]:
                return False
        return True