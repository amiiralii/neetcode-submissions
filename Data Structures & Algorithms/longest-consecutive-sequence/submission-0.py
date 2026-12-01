class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        def iterate(key: int, seq:dict):
            l = 0
            while key in seq:
                l += 1
                key = seq[key]
            return l
        sequences = defaultdict(int)
        for i in nums:
            sequences[i-1] = i
        max_len = 0
        for key in sequences.keys():
            max_len = max(max_len, iterate(key, sequences))
        return max_len

