class Solution:

    def encode(self, strs: List[str]) -> str:
        return "ñ".join(strs)

    def decode(self, s: str) -> List[str]:
        original = s.split("ñ")
        if len(original) == 0: return ""
        return s.split("ñ")

