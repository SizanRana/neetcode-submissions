class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # sequence = []
        # sequence_length = 0

        # for num in sorted(set(nums)):
        #     if len(sequence) == 0 or sequence[len(sequence) - 1] == num - 1:
        #         sequence.append(num)
        #     else:
        #         sequence_length = sequence_length if sequence_length > len(sequence) else len(sequence)
        #         sequence = [num]
        

        # return sequence_length if sequence_length > len(sequence) else len(sequence)

        
        nums_set = set(nums)
        sequence = 0

        for num in nums_set:
            if num - 1 not in nums_set:
                length = 0
                while num + length in nums_set:
                    length += 1
                    if length > sequence:
                        sequence = length
            
        
        return sequence
        



