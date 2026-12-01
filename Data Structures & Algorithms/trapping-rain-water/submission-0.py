class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, 0
        storage = 0
        while r < len(height)-1:
            if l == r:
                r += 1
                while height[l] > height[r]:
                    r += 1
                    if r == len(height):
                        r = l + 1
                        l += 1
                        continue
            elif r > l:
                min_limit = min(height[l], height[r])
                for i in range(l, r):
                    storage += min_limit - height[i]
                l = r
        return storage