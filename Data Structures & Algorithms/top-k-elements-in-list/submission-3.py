class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        ans = []
        res = [[] for i in range(n + 1)]

        freq = {}

        for num in nums:
            freq[num] = 1 + freq.get(num, 0)

        for key, value in freq.items():
            res[value].append(key)

        for i in range(n, 0, -1):
            for num in res[i]:
                if len(ans) == k:
                    return ans
                ans.append(num)

        return ans
