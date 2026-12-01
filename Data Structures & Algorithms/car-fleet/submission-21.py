class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if len(position) == 1:
            return 1
        cars = sorted( 
            [ {"position":i, "speed":j, "time":(target-i)/j} for i, j in zip(position, speed)], 
            key = lambda l:l["position"], reverse=True)
        stack = [cars[0]]
        for car in cars:
            if car["time"] > stack[-1]["time"]:
                stack.append(car)
        return len(stack)
