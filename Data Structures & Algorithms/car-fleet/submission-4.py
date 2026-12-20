class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = sorted(zip(position, speed), reverse=True)
        for p, s in cars:
            arrive_time = (target - p) / s
            if not stack:
                stack.append(arrive_time)
            elif stack and stack[-1] < arrive_time:
                stack.append(arrive_time)
            # print(stack)
        return len(stack)
