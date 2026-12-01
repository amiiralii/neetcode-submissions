class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower().replace(" ", "")
        for j in range(len(s)):
            if not ( s[j].isnumeric() or s[j].isalpha() ):
                s = s.strip(s[j])
        if len(s)==0 : return True
        start, end = -1, len(s)
        while start < end:
            start += 1
            end -= 1
            if s[start] != s[end]:
                return False
        return True