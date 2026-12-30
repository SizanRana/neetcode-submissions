class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        result = -1

        while l <= r:
            if target == nums[l]:
                result = l
                break
            elif target == nums[r]:
                result = r
                break

            mid = l + (r - l) // 2
            
            if nums[mid] == target:
                result = mid
                break

            if nums[l] <= nums[mid]:
                if nums[l] < target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if nums[mid] < target < nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

        return result
        