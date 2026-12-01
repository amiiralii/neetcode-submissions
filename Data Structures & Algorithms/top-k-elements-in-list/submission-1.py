class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        return list(set(sorted(nums)))[-k:]