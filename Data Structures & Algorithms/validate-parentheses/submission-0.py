class Solution:
    def isValid(self, s: str) -> bool:
        items = {"(" : 0, "[" : 0, "{" : 0}
        char_keys = {")" : "(", "]" : "[", "}" : "{"}
        if len(s) % 2 == 1:
            return False
        for char in s:
            if char in ["(", "[", "{"]:
                items[char] += 1
            else:
                if items[char_keys[char]] < 1:
                    return False
                else:
                    items[char_keys[char]] -= 1
        return True if sum(items.values()) == 0 else False