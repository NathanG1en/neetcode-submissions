class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
        n cars traveling to same dest on 1 lane highway 

        2 arrs, 
        position[i] -> ith car in milies
        speed[i] -> speed of ith car (mph)

        dest = target miles
        distance = rate * time
        target - starting_position = speed * t

        ex: 6 = 2mph * 3
        ex: 3 = 1mph * 3

        if t_2 >= t_1, bound by min(t_dest1, t_dest2)
        then they become a fleet
        '''
        n = len(position)
        stack = []

        combined = [[pos, speed] for pos, speed in zip(position, speed)]

        combined.sort(reverse=True)

        print(combined)
        for pos, speed in combined: 
            stack.append((target - pos) / speed)
            if len(stack) >= 2 and stack[-1] <= stack[-2]: 
                stack.pop()

        return len(stack)


