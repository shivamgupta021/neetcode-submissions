class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
            K frequent thinking of using stack etc
            brute force is just hashing then sort in descending order by values
        '''
        hashmap = {}
        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1

        count = [[] for i in range(len(nums) + 1)]
        for key, value in hashmap.items():
            count[value].append(key)
        
        ans = []
        for i in range(len(count) - 1, 0, -1):
            for num in count[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans