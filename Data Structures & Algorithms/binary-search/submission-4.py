class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)-1
        while left <= right:
            # if right - left <= 1:
            #     if nums[left] == target: return left
            #     elif nums[right] == target: return right
            #     else : return -1
            half = (left + right) // 2
            if target > nums[half]:
                left = half + 1
            elif target < nums[half]:
                right = half - 1
            else:
                return half
        return -1
 