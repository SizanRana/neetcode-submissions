class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        def binary_search(arr: List[List[int]] | List[int]) -> bool:
            min, max = 0, len(arr) - 1

            while min <= max:
                mid = min + (max - min) // 2

                if isinstance(arr[mid], list):
                    if target < arr[mid][0]:
                        max = mid - 1
                    elif target > arr[mid][-1]:
                        min = mid + 1
                    else:
                        return binary_search(arr[mid])
                elif arr[mid] == target:
                    return True
                elif target < arr[mid]:
                    max = mid - 1
                else:
                    min = mid + 1
            
            return False
        
        return binary_search(matrix)
        