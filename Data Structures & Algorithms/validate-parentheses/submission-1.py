class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        char_keys = {")" : "(", "]" : "[", "}" : "{"}
        if len(s) % 2 == 1:
            return False
        for char in s:
            if char in ["(", "[", "{"]:
                stack.append(char)
            else:
                if stack[-1] == char_keys[char]:
                    stack = stack[:-1]
                else:
                    False
        return True if len(stack) == 0 else False