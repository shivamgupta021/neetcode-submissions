class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)

        ans = []

        for idx, num in enumerate(nums):
            if idx > 0 and num == nums[idx - 1]:
                continue
            target = num * -1
            left = idx + 1
            right = len(nums) - 1
            while left < right:
                destination = nums[left] + nums[right]
                if destination == target:
                    ans.append([-target, nums[left], nums[right]])
                    left += 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    right -= 1
                elif destination > target:
                    right -= 1
                else:
                    left += 1

        return ans