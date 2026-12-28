class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [(p,s) for p,s in zip(position, speed)]
        pair.sort(reverse=True)
        fleets =0
        prevTime = float('-inf')
        for i in range(len(pair)):
            currCar = pair[i]
            currTime = (target-currCar[0])/currCar[1]
            if currTime > prevTime:
                fleets += 1
                prevTime = currTime
        return fleets

        