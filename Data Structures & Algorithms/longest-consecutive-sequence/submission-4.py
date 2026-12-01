class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sequences = defaultdict(int)
        if len(nums) == 0: return 0
        for i in set(nums):
            sequences[i] = 1
        max_len = 0
        curr_len = 0
        for i in range(min(sequences.keys()), max(sequences.keys())+1):
            if i in sequences.keys():
                curr_len += 1
            else:
                max_len = max(max_len, curr_len)
                curr_len = 0
        max_len = max(max_len, curr_len)   
        return max_len

