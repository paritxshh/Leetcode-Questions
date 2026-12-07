class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        ans = 0
        i, n = 0, len(hamsters)
        while i < n:
            if hamsters[i] == 'H':
                if i + 1 < n and hamsters[i + 1] == '.':
                    i += 2
                    ans += 1
                elif i and hamsters[i - 1] == '.':
                    ans += 1
                else:
                    return -1
            i += 1
        return ans