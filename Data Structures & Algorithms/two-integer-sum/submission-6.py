class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
            Simple standard problem
        '''
        seen = {}

        for idx, num in enumerate(nums):
            diff = target - num
            if diff in seen and seen[diff] != idx:
                return [seen[diff], idx]
            seen[num] = idx

        return []