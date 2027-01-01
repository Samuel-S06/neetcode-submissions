class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Make tuple array of position, speed
        carList  = []
        for i in range(len(speed)):
            carList.append((position[i], speed[i]))

        # sort in desc order by position
        # sorting in ascend order if ambiguous how many times it can merge into a fleet
        carList = sorted(carList, key=lambda x: x[0], reverse=True)

        # len(stack) == number of fleets
        stack = []
        for i in range(len(carList)):
            pos = carList[i][0]
            sp = carList[i][1]

            time = (target - pos) / sp
            # if car ahead is faster, append to stack --> diff fleet
            if not stack or stack[-1] < time:
                stack.append(time)
            
            # if car is slower or same speed, don't append --> part of same fleet
        return len(stack)





        