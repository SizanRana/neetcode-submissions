class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []

        l = 0
        q = collections.deque()

        for index, num in enumerate(nums):
            while q and nums[q[-1]] < num:
                q.pop()
            q.append(index)

            if l > q[0]:
                q.popleft()
            
            if index + 1 >= k:
                output.append(nums[q[0]])
                l += 1
            


        return output
        