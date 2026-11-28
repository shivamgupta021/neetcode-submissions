class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        Step 1 - Input constraints
            - Looking at the input constraints, we know that O(n^2) isnt a plausible solution, so we need a O(N) solution
        Pretty easy question, no need to go thru all the steps and waste time
        """
        hashmap = {}

        for num in nums:
            if num in hashmap:
                return True
            hashmap[num] = hashmap.get(num, 0) + 1

        return False