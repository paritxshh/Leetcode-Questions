
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        from functools import lru_cache

        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):
            # diff > 0: s1 has diff unmatched characters
            # diff < 0: s2 has -diff unmatched characters

            if i == n and j == m:
                return diff == 0

            # Process digits in s1
            if i < n and s1[i].isdigit():
                num = 0
                k = i

                while k < n and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                    k += 1

            # Process digits in s2
            if j < m and s2[j].isdigit():
                num = 0
                k = j

                while k < m and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True
                    k += 1

            # Match letters when there is no length difference
            if diff == 0:
                if (i < n and j < m and
                    s1[i].isalpha() and
                    s2[j].isalpha() and
                    s1[i] == s2[j]):
                    return dfs(i + 1, j + 1, 0)

            # Consume a letter from s1
            if diff < 0 and i < n and s1[i].isalpha():
                if dfs(i + 1, j, diff + 1):
                    return True

            # Consume a letter from s2
            if diff > 0 and j < m and s2[j].isalpha():
                if dfs(i, j + 1, diff - 1):
                    return True

            return False

        return dfs(0, 0, 0)