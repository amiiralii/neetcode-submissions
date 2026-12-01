class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower().replace(" ","")
        if len(s)==0 : return True
        start, end = -1, len(s)
        while start < end:
            start += 1
            end -= 1
            if not (s[start].isnumeric() or s[start].isalpha()):
                start += 1
            if not (s[end].isnumeric() or s[end].isalpha()):
                end -= 1
            if start > len(s)-1: 
                return True
            if s[start] != s[end]:
                return False
        return True