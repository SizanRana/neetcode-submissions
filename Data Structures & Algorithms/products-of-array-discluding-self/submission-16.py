class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        postfix = postfix = [0] * (len(nums) - 1)
        result = []

        for index, num in enumerate(nums):
            if index == 0:
                prefix.append(num)
                postfix.append(nums[len(nums) - 1])
            else:
                prefix.append(prefix[index - 1] * num)
                postfix[len(postfix) - (index + 1)] = postfix[len(postfix) - index] * nums[len(nums) - (index + 1)]
        
        for index, num in enumerate(nums):
            if index == 0:
                result.append(postfix[1])
                continue
            
            if index == len(nums) - 1:
                result.append(prefix[index - 1])
                continue
            
            result.append(prefix[index - 1] * postfix[index + 1])

        return result