class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        prod = 1
        zeros = 0

        for num in nums:
            if num == 0:
                zeros += 1
            else:
                prod *= num
        
        if zeros > 1:
            result[:] = [0] * len(nums)
            return result

        for num in nums:
            if num == 0:
                result.append(prod)
                continue
            elif zeros > 0:
                result.append(0)
            else:
                result.append(prod // num)
            
            
        
        return result

