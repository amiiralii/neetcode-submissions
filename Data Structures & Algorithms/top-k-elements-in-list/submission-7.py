class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for n in set(nums):
            freq[n] = nums.count(n)
        return [it[0] for it in sorted(freq.items(), key = lambda x:x[1])[-k:]]