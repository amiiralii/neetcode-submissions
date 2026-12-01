class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, 0
        if len(height) == 0: 
            return 0
        while height[l] == 0 :
            l += 1
        r = l
        storage = 0
        while r < len(height) and l < len(height):
            if l == r:
                if l == len(height) - 1:
                    return storage
                r += 1
                while height[r] < height[l] and l != r:
                    if r == len(height)-1:
                        l += 1
                        r = l
                    else:
                        r += 1
            elif r > l:
                min_limit = min(height[l], height[r])
                for i in range(l, r):
                    storage += min_limit - height[i]
                l = r
        return storage