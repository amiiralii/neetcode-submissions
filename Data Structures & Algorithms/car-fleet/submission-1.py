class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted([ (i,j,0) for i, j in zip(position, speed)], key = lambda l:l[0])
        for car in cars:
            car[2] = -( -(target - car[0]) // car[1])
        fleets = 0
        for i in range(len(cars)):
            if car[i][2] <= car[i+1][2]:
                fleets+=1
        return fleets
