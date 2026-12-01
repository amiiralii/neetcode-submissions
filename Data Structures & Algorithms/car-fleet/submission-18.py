class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if len(position) == 1:
            return 1
        cars = sorted( 
            [ {"position":i, "speed":j, "time":0} for i, j in zip(position, speed)], 
            key = lambda l:l["position"], reverse=True)
        for car in cars:
            car["time"] = (target - car["position"]) / car["speed"]
        fleets = 0
        for i in range(len(cars)-1):
            if cars[i]["time"] <= cars[i+1]["time"]:
                fleets+=1
        if cars[-1]["time"] <= cars[-2]["time"]:
                fleets+=1
        # print(cars)
        return fleets if fleets > 0 else 1
