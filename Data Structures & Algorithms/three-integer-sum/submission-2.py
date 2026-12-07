class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        triplets = []
        
        for index, num in enumerate(nums):
            if index > 0 and num == nums[index - 1]: 
                continue

            left, right = index + 1, len(nums) - 1
            

            while left < right:
                sum = num + nums[right] + nums[left]
                if sum < 0:
                    left += 1
                elif sum > 0:
                    right -= 1
                else:
                    triplets.append([num, nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1

        return triplets


        
