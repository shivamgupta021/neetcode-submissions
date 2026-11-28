class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
            Output format is string of string, so can be solved via recursion but input is 10 ^ 4 so cant be N^2
            okay so, in string problems, we can think of - only have 26 alphabets, so no need for hashmap as well
        '''
        hashmap = defaultdict(list)
        for word in strs:
            frequency = [0] * 26
            for char in word:
                frequency[ord(char) - ord('a')] += 1
            hashmap[tuple(frequency)].append(word)
        
        return list(hashmap.values())