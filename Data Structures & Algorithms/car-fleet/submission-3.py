class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        speed_map = defaultdict(int)

        for i in range(len(position)):
            speed_map[position[i]] = speed[i]

        fleet = []

        for p in sorted(position)[::-1]:
            time = (target - p) / speed_map[p]
            if not fleet or time > fleet[-1]:
                fleet.append(time)

        return len(fleet)
        