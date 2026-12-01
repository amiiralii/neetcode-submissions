class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for n in range(len(nums)):
            for c in range(n+1,len(nums)):
                if n+c == target:
                    return list[n,c]