class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
            Again a simple hashmap question
        '''
        n, m = len(s), len(t)
        h1, h2 = {}, {}
        h1[s[0]], h2[t[0]] = 1, 1

        for i in range(1, n):
            h1[s[i]] = h1.get(s[i], 0) + 1

        for i in range(1, m):
            h2[t[i]] = h2.get(t[i], 0) + 1
        
        return h1 == h2